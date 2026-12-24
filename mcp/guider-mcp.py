#!/usr/bin/env python3
"""
guider-mcp.py — MCP server exposing Guider performance analysis tools.

10 MCP tools (camelCase):
  systemMonitor   bpfTrace       ftraceProfile   networkTrace
  androidPerf     memoryAnalyze  visualize       logAnalyze
  runCommand      guiderHelp

Start:
    python3 guider-mcp.py
or via .mcp.json stdio transport (Claude Code picks this up automatically).
"""

from __future__ import annotations

import asyncio
import json
import os
import sys
import logging
from typing import Any, TypedDict

# ---------------------------------------------------------------------------
# Ensure catalog/adapter are importable from the same directory
# ---------------------------------------------------------------------------
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from guider_adapter import get_adapter, validate_path_coverage
from guider_catalog import (
    CATALOG,
    BLOCKED_COMMANDS,
    MCP_TOOL_NAMES,
    get_tool_commands,
    get_all_tool_commands,
    validate_catalog,
    validate_openai_function_defs,
)

# Support both mcp SDK v1.x (FastMCP) and v2.x (MCPServer). The subset of the
# API guider-mcp.py exercises — constructor(name, instructions=), .tool(name,
# title, description, annotations, meta, structured_output), TypedDict-return
# -> outputSchema derivation, registering an already-defined+docstring-patched
# function via a plain mcp.tool(...)(fn) call, and run(transport="stdio") —
# was verified identical between 1.28.1 and 2.2.0; see mcp/MCP_V2_MIGRATION.md.
# Prefer v2 (speaks the newer 2026-07-28 protocol) when installed, else v1.
try:
    from mcp.server.mcpserver import MCPServer
except ImportError:
    try:
        from mcp.server.fastmcp import FastMCP as MCPServer
    except ImportError:
        print(
            "ERROR: 'mcp' package not found.\n"
            "Install with:  pip install 'mcp>=1.28.0,<3.0.0'",
            file=sys.stderr,
        )
        sys.exit(1)

logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger("guider-mcp")

# ---------------------------------------------------------------------------
# MCPServer (mcp SDK v1.x FastMCP or v2.x MCPServer — see import shim above
# and mcp/MCP_V2_MIGRATION.md for the compatibility notes)
# ---------------------------------------------------------------------------
mcp = MCPServer(
    "guider",
    instructions=(
        "Guider Linux/Android performance analysis toolkit. "
        "10 tools covering system monitoring, BPF tracing, ftrace profiling, "
        "network tracing, Android performance, memory analysis, visualization, "
        "log analysis, generic command execution, and built-in help."
    ),
)

adapter = get_adapter()

# Validate catalog integrity at startup — log warnings if broken
for _issue in validate_catalog():
    logger.warning("catalog: %s", _issue)

# Validate openapi/function_definitions_openai.json against CATALOG at startup
for _issue in validate_openai_function_defs():
    logger.warning("catalog: %s", _issue)

# Warn about CATALOG commands whose main_arg looks path-shaped but isn't
# covered by any main_arg/target_pid validation set in guider_adapter.py
for _issue in validate_path_coverage():
    logger.warning("catalog: %s", _issue)

# Pre-built frozensets of allowed commands per tool (avoid repeated O(n) scans).
# runCommand/guiderHelp are excluded — they don't gate on a fixed command enum
# (runCommand is a CATALOG pass-through, guiderHelp takes no `command` arg).
_ALLOWED: dict[str, frozenset] = {
    t: frozenset(get_tool_commands(t))
    for t in MCP_TOOL_NAMES
    if t not in ("runCommand", "guiderHelp")
}
assert set(_ALLOWED) == set(MCP_TOOL_NAMES) - {"runCommand", "guiderHelp"}

# Reverse index: command name → correct MCP tool name (for helpful error messages)
_CMD_TO_TOOL: dict[str, str] = {cmd: meta["mcp_tool"] for cmd, meta in CATALOG.items()}


# ---------------------------------------------------------------------------
# Structured output (MCP 2025-06-18+ outputSchema/structuredContent) — the
# adapter envelope always populates these 8 keys (see GuiderAdapter.run()),
# so a TypedDict return annotation lets MCPServer derive a precise outputSchema
# instead of the free-form object schema a bare `dict[str, Any]` would get.
# ---------------------------------------------------------------------------
class _GuiderResultBase(TypedDict):
    ok: bool
    command: str
    timestamp: float
    duration_sec: float
    data: Any
    truncated: bool
    warnings: list[str]
    error: str | None


class GuiderResult(_GuiderResultBase, total=False):
    # present only for visualize: files the call created/rewrote, and the
    # parsed call tree when report=True
    output_files: list[str]
    report: Any


# ---------------------------------------------------------------------------
# Helper: build result summary for the LLM
# ---------------------------------------------------------------------------
def _wrap(result: dict[str, Any]) -> GuiderResult:
    """Sanitise the adapter envelope into plain JSON-safe types.

    Kept as a JSON round-trip (rather than returning `result` as-is) so any
    non-JSON-native value (e.g. datetime) is coerced the same way the old
    `json.dumps(..., default=str)` string form used to, now producing a dict
    for MCP structured content instead of a serialised string.
    """
    if result.get("truncated"):
        result.setdefault("warnings", []).insert(0, "output truncated to 500 KB")
    return json.loads(json.dumps(result, ensure_ascii=False, default=str))


def _err(msg: str) -> GuiderResult:
    """Build a simple {"ok": False, "error": msg} envelope."""
    return _wrap({"ok": False, "error": msg})


def _wrong_tool_error(command: str, tool_name: str) -> GuiderResult:
    """Return a structured error pointing to the correct MCP tool."""
    correct = _CMD_TO_TOOL.get(command)
    hint = (
        f" Try {correct}(command='{command}', ...)."
        if correct
        else " Use guiderHelp() to list available commands."
    )
    return _err(f"'{command}' is not in {tool_name}.{hint}")


# ---------------------------------------------------------------------------
# 1. systemMonitor
# ---------------------------------------------------------------------------
# NOTE: no @mcp.tool() here — MCPServer's Tool.from_function() snapshots
# fn.__doc__ into an immutable Tool.description at decoration time, so
# registering before the <<COMMANDS>> docstring patch below would freeze
# the placeholder forever. Registration happens after patching, at the
# bottom of this file.
def systemMonitor(
    command: str,
    duration: int = 5,
    interval: int = 1,
    target: str = "",
    extra_opts: list[str] | None = None,
) -> GuiderResult:
    """
    System-wide resource monitoring (CPU, memory, IO, threads, containers, etc.).

    Commands: <<COMMANDS>>

    Args:
        command:    guider sub-command name (e.g. "ttop")
        duration:   monitoring duration in seconds (default 5)
        interval:   sampling interval in seconds (default 1)
        target:     optional process name or PID to filter (-g)
        extra_opts: list of -q KEY[:VALUE] option strings
    """
    if command not in _ALLOWED["systemMonitor"]:
        return _wrong_tool_error(command, "systemMonitor")
    result = adapter.run(
        command,
        duration=duration,
        interval=interval,
        target_pid=target or None,
        extra_opts=list(extra_opts or []),
    )
    return _wrap(result)


# ---------------------------------------------------------------------------
# 2. bpfTrace
# ---------------------------------------------------------------------------
def bpfTrace(
    command: str,
    duration: int = 10,
    interval: int = 1,
    target: str = "",
    func_name: str = "",
    extra_opts: list[str] | None = None,
    device_id: str = "",
) -> GuiderResult:
    """
    eBPF-based kernel/user tracing (requires CAP_BPF or root, kernel ≥5.8).

    Commands: <<COMMANDS>>

    Args:
        command:    guider sub-command name (e.g. "bpfstacktop")
        duration:   tracing duration in seconds (default 10)
        interval:   display interval in seconds (default 1)
        target:     optional process name or PID to filter (-g)
        func_name:  kernel function name for bpftop/bpfsnoop (passed as positional arg)
        extra_opts: list of -q KEY[:VALUE] option strings (e.g. ["LAT", "ADDUSERSTACK"]);
                    options of every command: BPFSTATS (run count/time/CPU% of its BPF programs),
                    PRINTSUMMARY (final summary without -o, bpfrunqtop);
                    snoop commands that use a perf ring buffer: RINGPAGES:<N> (power of two, default 64),
                    a "N events lost" warning means it should be enlarged
        device_id:  Android device serial for bpfbinder* commands (adb -s <device_id>)
    """
    if command not in _ALLOWED["bpfTrace"]:
        return _wrong_tool_error(command, "bpfTrace")

    result = adapter.run(
        command,
        duration=duration,
        interval=interval,
        target_pid=target or None,
        extra_opts=list(extra_opts or []),
        main_arg=func_name or None,
        device_id=device_id or None,
    )
    return _wrap(result)


# ---------------------------------------------------------------------------
# 3. ftraceProfile
# ---------------------------------------------------------------------------
def ftraceProfile(
    command: str,
    duration: int = 3,
    interval: int = 1,
    target: str = "",
    input_file: str = "",
    extra_opts: list[str] | None = None,
) -> GuiderResult:
    """
    ftrace / perf / ptrace-based function profiling and tracing.
    Genuine ftrace commands require root and kernel ≥4.4 and are serialized to
    1 concurrent run (tracefs semaphore); ptrace-based commands (utrace, btrace,
    strace, pytrace, sigtrace) and perf-based commands (utop, pmutop, fperf, stat)
    need neither. filerec/genrec are not ftrace-based either (no root/kernel
    requirement for genrec; filerec still needs root for /proc access).

    Commands: <<COMMANDS>>

    Args:
        command:    guider sub-command name (e.g. "trtop")
        duration:   profiling duration in seconds (default 3)
        interval:   display interval in seconds (default 1)
        target:     optional process name or PID to filter (-g)
        input_file: path to a .dat file previously recorded by rec/funcrec/
                    iorec/sysrec/genrec, for offline analysis (-I); required
                    by "report"
        extra_opts: list of -q KEY[:VALUE] option strings
    """
    if command not in _ALLOWED["ftraceProfile"]:
        return _wrong_tool_error(command, "ftraceProfile")
    result = adapter.run(
        command,
        duration=duration,
        interval=interval,
        target_pid=target or None,
        input_file=input_file or None,
        extra_opts=list(extra_opts or []),
    )
    return _wrap(result)


# ---------------------------------------------------------------------------
# 4. networkTrace
# ---------------------------------------------------------------------------
def networkTrace(
    command: str,
    duration: int = 10,
    interval: int = 1,
    target: str = "",
    input_file: str = "",
    extra_opts: list[str] | None = None,
) -> GuiderResult:
    """
    Network performance tracing (TCP retransmits, packet drops, latency, etc.).

    Commands: <<COMMANDS>>

    pcaptop shows top network flows of a live capture (root or CAP_NET_RAW) or,
    with input_file, of a pcap/pcapng file (no privilege). Its output can carry
    packet payloads (passwords, tokens, personal data) straight into this
    conversation; pass extra_opts=["PAYLOADSIZE:0"] to hide them. -q PCAPSAVE
    (writing a pcap file) is not available through MCP.

    Args:
        command:    guider sub-command name (e.g. "bpftcpretrans")
        duration:   tracing duration in seconds (default 10); for pcaptop with
                    input_file, seconds of the file's packet time to analyse
        interval:   display interval in seconds (default 1)
        target:     optional process name or PID to filter (-g)
        input_file: pcap/pcapng file (optionally gzip/xz) for offline analysis
                    (-I); only pcaptop accepts it
        extra_opts: list of -q KEY[:VALUE] option strings
    """
    if command not in _ALLOWED["networkTrace"]:
        return _wrong_tool_error(command, "networkTrace")
    if input_file and command != "pcaptop":
        return _err(f"'{command}' does not accept input_file (only pcaptop reads a capture file)")
    result = adapter.run(
        command,
        duration=duration,
        interval=interval,
        target_pid=target or None,
        input_file=input_file or None,
        extra_opts=list(extra_opts or []),
    )
    return _wrap(result)


# ---------------------------------------------------------------------------
# 5. androidPerf
# ---------------------------------------------------------------------------
def androidPerf(
    command: str,
    duration: int = 3,
    interval: int = 1,
    device_id: str = "",
    input_file: str = "",
    extra_opts: list[str] | None = None,
    sub_command: str = "",
    target: str = "",
) -> GuiderResult:
    """
    Android performance analysis (Perfetto, Binder, ATrace, logcat, CAN, etc.).
    Requires adb connection for most commands.

    Commands: <<COMMANDS>>

    Args:
        command:     guider sub-command name (e.g. "perfetto")
        duration:    monitoring duration in seconds (default 3)
        interval:    display interval in seconds (default 1)
        device_id:   Android device serial (adb -s <device_id>); leave empty for default
        input_file:  path to existing trace file for offline analysis (-I)
        extra_opts:  list of -q KEY[:VALUE] option strings (e.g. ["PERF:5s", "CPUFREQ"])
        sub_command: positional main argument, reused across several commands:
                     - andcmd: sub-command (e.g. "getselinux", "getpkglist",
                       "getproclist", "getbinderstats", "getappstat", "getpkgattr")
                     - getprop: property name/wildcard (e.g. "ro.build.*")
                     - watchprop: property name/wildcard, optionally "|value"
                     - bugrep: optional output directory
                     Ignored for other commands.
        target:      process name or PID to filter (-g); required by sperf/hprof
    """
    if command not in _ALLOWED["androidPerf"]:
        return _wrong_tool_error(command, "androidPerf")
    result = adapter.run(
        command,
        duration=duration,
        interval=interval,
        device_id=device_id or None,
        input_file=input_file or None,
        extra_opts=list(extra_opts or []),
        main_arg=sub_command or None,
        target_pid=target or None,
    )
    return _wrap(result)


# ---------------------------------------------------------------------------
# 6. memoryAnalyze
# ---------------------------------------------------------------------------
def memoryAnalyze(
    command: str,
    duration: int = 3,
    interval: int = 1,
    target: str = "",
    extra_opts: list[str] | None = None,
) -> GuiderResult:
    """
    Memory analysis: duplicate mapping detection, leak tracking, OOM monitoring.

    Commands: <<COMMANDS>>

    Args:
        command:    guider sub-command name (e.g. "checkdup")
        duration:   monitoring duration in seconds (default 3); 0 for one-shot
        interval:   display interval in seconds (default 1)
        target:     optional process name or PID to filter (-g)
        extra_opts: list of -q KEY[:VALUE] option strings (e.g. ["SKIPEXMAPPED"])
    """
    if command not in _ALLOWED["memoryAnalyze"]:
        return _wrong_tool_error(command, "memoryAnalyze")
    result = adapter.run(
        command,
        duration=duration if duration > 0 else None,
        interval=interval,
        target_pid=target or None,
        extra_opts=list(extra_opts or []),
    )
    return _wrap(result)


# ---------------------------------------------------------------------------
# 7. visualize
# ---------------------------------------------------------------------------
_DRAWAVG_COMMANDS = {"drawavg", "drawcpuavg", "drawmemavg", "drawvssavg", "drawrssavg"}

# Commands that read their data from one or more files given as plain
# positional args (guider merges/compares them itself). The drawavg family
# additionally REQUIRES at least 2 files.
_MULTI_INPUT_COMMANDS = _DRAWAVG_COMMANDS | {
    "drawflame", "drawflamediff", "drawdiff", "drawhist", "drawviolin",
    "drawscatter", "drawlat",
}
# drawflamediff compares exactly two sample sets
_EXACT_INPUT_COUNT = {"drawflamediff": 2}

# File extensions guider's draw commands can emit
_DRAW_OUTPUT_EXTS = (".svg", ".png", ".pdf", ".ps", ".eps", ".html", ".json")

# -q options under which a successful draw legitimately writes no file
_NO_FILE_OPTS = {"SKIPSVG", "JSONREPORT", "TREE"}

# JSON report mode: guider prints the whole call tree, which is far larger than
# the default 500 KB stdout cap. Read up to this much, then return the report
# only if it still fits _REPORT_MAX_BYTES once parsed (never a truncated blob).
_REPORT_READ_BYTES = 8 * 1024 * 1024
_REPORT_MAX_BYTES = 512 * 1024
_REPORT_ECHO_BYTES = 2000  # text shown when the report cannot be attached


def _snapshot_dir(path: str) -> dict[str, tuple[int, int, int]]:
    """Map each regular file directly under `path` to (mtime_ns, size, inode)."""
    snap: dict[str, tuple[int, int, int]] = {}
    try:
        with os.scandir(path) as it:
            for ent in it:
                try:
                    if ent.is_file(follow_symlinks=False):
                        st = ent.stat(follow_symlinks=False)
                        # guider renames the old output and writes a new inode,
                        # so the inode catches a rewrite that keeps the same
                        # size and a coarse mtime
                        snap[ent.path] = (st.st_mtime_ns, st.st_size, st.st_ino)
                except OSError:
                    continue
    except OSError:
        pass
    return snap


def _is_backup_name(path: str) -> bool:
    """True for the '<name>_old.<ext>' copy guider leaves when it replaces an
    existing output (UtilMgr.prepareForImageFile)."""
    return os.path.splitext(os.path.basename(path))[0].endswith("_old")


def _changed_outputs(
    before: dict[str, tuple[int, int, int]],
    after: dict[str, tuple[int, int, int]],
) -> list[str]:
    """New or rewritten draw output files, excluding *_old backups."""
    out = []
    for path, sig in after.items():
        if before.get(path) == sig:
            continue
        if not path.lower().endswith(_DRAW_OUTPUT_EXTS) or _is_backup_name(path):
            continue
        out.append(path)
    return sorted(out)


def _output_watch_dirs(
    command: str, output_dir: str, input_paths: list[str]
) -> list[str]:
    """Directories guider may write a draw output into.

    With -o <dir> guider writes there. Without it, guider writes next to each
    input file (UtilMgr.prepareForImageFile); drawconn has no input file and
    writes to the working directory.
    """
    if output_dir:
        return [os.path.realpath(output_dir)]
    if command == "drawconn":
        return [os.getcwd()]
    dirs = []
    for p in input_paths:
        d = os.path.dirname(os.path.realpath(p))
        if d and d not in dirs:
            dirs.append(d)
    # several inputs without -o are merged under the name "merged", which
    # guider resolves against its working directory (UtilMgr.getInputNames),
    # i.e. this server's, not the inputs' directory
    if len(input_paths) > 1:
        cwd = os.path.realpath(os.getcwd())
        if cwd not in dirs:
            dirs.append(cwd)
    return dirs


def _validated_output_files(
    paths: list[str], inputs: list[str]
) -> list[str]:
    """Drop anything the adapter would refuse to read, plus the inputs
    themselves (an input rewritten in place is not a produced output)."""
    real_inputs = {os.path.realpath(p) for p in inputs}
    keep = []
    for p in paths:
        real = os.path.realpath(p)
        if real in real_inputs:
            continue
        if adapter._is_sensitive_path(real):  # pylint: disable=protected-access
            continue
        keep.append(real)
    return keep


def visualize(
    command: str,
    input_file: str = "",
    input_files: list[str] | None = None,
    target: str = "",
    extra_opts: list[str] | None = None,
    draw_format: str = "",
    draw_layout: str = "",
    top_number: int = 0,
    output_dir: str = "",
    report: bool = False,
) -> GuiderResult:
    """
    Generate performance graphs and visualizations from recorded data files.

    Commands: <<COMMANDS>>

    The result's `output_files` lists the absolute paths of the graph files
    this call created or rewrote (a previous output that guider renamed to
    `*_old.*` is not listed).

    Note: drawconn does NOT read a data file — it's a live scan of the
    current IPC pipe/socket connections. Pass an optional PID via `target`
    to focus the graph on one process; leave both input_file and target
    empty to show all connections.

    Multiple input files: drawflame (merged into one graph), drawflamediff
    (exactly 2 files, baseline first), drawdiff, drawhist, drawviolin,
    drawscatter and drawlat accept an `input_files` list. The drawavg-family
    commands (drawavg, drawcpuavg, drawmemavg, drawvssavg, drawrssavg) average
    data across MULTIPLE recorded files and require `input_files` (>= 2 paths).
    For these commands, a single `input_file` is accepted as a one-element list
    (except the drawavg family and drawflamediff).

    Every other command requires input_file.

    report=True (drawflame): instead of an SVG, return the call tree as
    parsed JSON under `report` (guider -q JSONREPORT,SKIPSVG). Nodes are
    {"cnt": samples, "child": {...}}. Use -q MINWIDTH:<percent> in extra_opts
    to keep it small; a tree larger than 512 KB is not returned.
    report=True (drawbug): the dashboard is still written (see output_files)
    and the machine-readable summary is returned under `report`: verdict
    (red/amber/green and reasons), device, perf headline numbers, log
    (levels, event category counts, status), events (crash/ANR files),
    videos, skipped members, sectionsFailed. Use it to triage a bugrec
    without reading the HTML.

    Args:
        command:     guider sub-command name (e.g. "drawflame")
        input_file:  path to the recorded data file; required for every
                     command except drawconn and those that take input_files
        input_files: list of recorded data file paths, passed as positional
                     args; see the multiple-input commands above
        target:      optional PID to focus on; used only by drawconn
                     (ignored by every other command)
        extra_opts:  list of -q KEY[:VALUE] option strings
        draw_format: image output format (-F): svg/png/pdf/ps/eps/html
        draw_layout: graph layout spec (-L), e.g. "C:CPU|M:Memory". Only the
                     generic "draw" command reads this; every single-purpose
                     draw* command hardcodes its own layout and ignores it.
        top_number:  top-N number to show in the graph (-T). Has no effect on
                     drawmem/drawmemavg, whose default view has no per-process
                     top-N panel; use drawcpu/drawvss/drawrss for that.
        output_dir:  directory to write the generated graph file to (-o)
        report:      drawflame or drawbug: return the JSON report (see above)
    """
    if command not in _ALLOWED["visualize"]:
        return _wrong_tool_error(command, "visualize")

    opts = list(extra_opts or [])

    if report:
        if command not in ("drawflame", "drawbug"):
            return _err(
                "report=True is only supported by drawflame and drawbug"
            )
        have = {o.split(":", 1)[0].strip().upper() for o in opts}
        # drawbug still writes its page: only drawflame skips the image #
        wanted = (
            ("JSONREPORT",)
            if command == "drawbug"
            else ("JSONREPORT", "SKIPSVG")
        )
        for key in wanted:
            if key not in have:
                opts.append(key)

    common_kwargs = {
        "extra_opts": opts,
        "draw_format": draw_format or None,
        "draw_layout": draw_layout or None,
        "top_number": top_number or None,
        "output_dir": output_dir or None,
        "json_output": False,  # visualization produces HTML/SVG output files
    }
    if report:
        common_kwargs["max_output_bytes"] = _REPORT_READ_BYTES
        # with -o guider writes the JSON report of drawflame into
        # <dir>/guider.out instead of stdout, where it cannot be attached to
        # the result. drawbug prints its report on stdout even with -o (it
        # needs -o for its page) #
        if command != "drawbug":
            common_kwargs["output_dir"] = None

    # collect the input files this call will read (for output-dir discovery)
    inputs: list[str] = []
    if command == "drawconn":
        pass
    elif command in _MULTI_INPUT_COMMANDS:
        if input_files and input_file:
            return _err("pass either input_file or input_files, not both")
        inputs = list(input_files or ([input_file] if input_file else []))
        if command in _DRAWAVG_COMMANDS and len(inputs) < 2:
            return _err(f"'{command}' requires input_files with at least 2 file paths")
        if not inputs:
            return _err(f"'{command}' requires input_file or input_files")
        exact = _EXACT_INPUT_COUNT.get(command)
        if exact and len(inputs) != exact:
            return _err(f"'{command}' requires input_files with exactly {exact} file paths")
    else:
        if input_files:
            return _err(f"'{command}' takes a single input_file, not input_files")
        if not input_file:
            return _err("input_file is required for visualize commands")
        inputs = [input_file]

    # snapshot candidate output directories before running so files this call
    # produced can be told apart from pre-existing ones
    watch = _output_watch_dirs(command, output_dir, inputs)
    before = {d: _snapshot_dir(d) for d in watch}

    if command == "drawconn":
        result = adapter.run(command, main_arg=target or None, **common_kwargs)
    elif command in _MULTI_INPUT_COMMANDS:
        result = adapter.run(command, input_files=inputs, **common_kwargs)
    else:
        result = adapter.run(command, input_file=input_file, **common_kwargs)

    produced: list[str] = []
    for d in watch:
        produced += _changed_outputs(before[d], _snapshot_dir(d))
    result["output_files"] = _validated_output_files(produced, inputs)

    if report:
        _attach_report(result, command)
    elif (
        command != "drawconn"
        and result.get("ok")
        and not result["output_files"]
        and not ({o.split(":", 1)[0].strip().upper() for o in opts} & _NO_FILE_OPTS)
    ):
        # guider exits 0 even when a draw command fails (e.g. matplotlib missing,
        # unparsable input); a draw that wrote no file must not read as success
        result["ok"] = False
        result["error"] = (
            "no output file was produced"
            + (": " + result["warnings"][-1][:300] if result.get("warnings") else "")
            + " (see data for guider's output)"
        )
    return _wrap(result)


def _attach_report(result: dict[str, Any], command: str = "drawflame") -> None:
    """Parse the JSONREPORT stdout of drawflame or drawbug into result["report"].

    On any problem the raw text stays in result["data"] untouched except for
    the usual cap, and a warning explains why no report was attached.
    """
    data = result.get("data")
    if not isinstance(data, str):
        return
    if result.get("truncated"):
        result.setdefault("warnings", []).append(
            "report not attached: JSON output exceeded the read limit; "
            "re-run with -q MINWIDTH:<percent> or stricter filters"
        )
        result["data"] = data[:_REPORT_ECHO_BYTES]
        return
    objects = adapter._parse_json_stream(data)  # pylint: disable=protected-access
    if not objects:
        result.setdefault("warnings", []).append(
            "report not attached: no JSON found in guider output"
        )
        result["data"] = data[:_REPORT_ECHO_BYTES]
        return
    # take the report object itself: a size marker in guider's log lines such
    # as "start checking 'x' [64]..." parses as a one-element JSON array and
    # would otherwise be picked up as the first object
    key = "drawbug" if command == "drawbug" else "STACK"
    tree = next(
        (o for o in objects if isinstance(o, dict) and key in o), None
    )
    if tree is None:
        result.setdefault("warnings", []).append(
            "report not attached: no %s found in guider output"
            % ("drawbug summary" if command == "drawbug" else "call tree (STACK)")
        )
        result["data"] = data[:_REPORT_ECHO_BYTES]
        return
    if command == "drawbug":
        # {"drawbug": {<input>: {<summary>}}}: hand over the summary of the
        # first input, the page itself is listed in output_files #
        try:
            tree = list(tree["drawbug"].values())[0]
        except (AttributeError, IndexError, KeyError, TypeError):
            pass
    size = len(json.dumps(tree, ensure_ascii=False, default=str))
    if size > _REPORT_MAX_BYTES:
        result.setdefault("warnings", []).append(
            "report not attached: call tree is %d KB (limit %d KB); "
            "re-run with -q MINWIDTH:<percent> or stricter filters"
            % (size // 1024, _REPORT_MAX_BYTES // 1024)
        )
        result["data"] = ""
        return
    result["report"] = tree
    # the JSON now lives under `report`; do not echo it a second time
    result["data"] = ""


# ---------------------------------------------------------------------------
# 8. logAnalyze
# ---------------------------------------------------------------------------
def logAnalyze(
    command: str,
    duration: int = 10,
    interval: int = 1,
    target: str = "",
    input_file: str = "",
    extra_opts: list[str] | None = None,
    json_output: bool = False,
) -> GuiderResult:
    """
    Log streaming and analysis (kernel messages, DLT, journald, Android logcat, etc.).

    Commands: <<COMMANDS>>

    Note: logand/logdlt/logjrl/logkmsg/logsys/logtrace WRITE a single message
    to their log sink and never produce JSON. printand/printkmsg/printdlt/
    printjrl/printtrace/printsyslog READ/stream the log source and support
    json_output=True and target (-g) filtering.

    Args:
        command:     guider sub-command name (e.g. "printkmsg")
        duration:    streaming duration in seconds for live logs (default 10)
        interval:    sampling interval in seconds for streaming logs (default 1)
        target:      optional process/tag name or PID to filter (-g); printX only
        input_file:  path to existing log file for offline analysis (-I)
        extra_opts:  list of -q KEY[:VALUE] option strings (e.g. ["FILTER:tag"])
        json_output: request JSON output (-J); only the printX read commands support it
    """
    if command not in _ALLOWED["logAnalyze"]:
        return _wrong_tool_error(command, "logAnalyze")
    result = adapter.run(
        command,
        duration=duration,
        interval=interval,
        target_pid=target or None,
        input_file=input_file or None,
        extra_opts=list(extra_opts or []),
        json_output=json_output,
    )
    return _wrap(result)


# ---------------------------------------------------------------------------
# 9. runCommand
# ---------------------------------------------------------------------------
@mcp.tool(title="Run Command")
def runCommand(
    command: str,
    duration: int = 3,
    interval: int = 1,
    target: str = "",
    input_file: str = "",
    device_id: str = "",
    extra_opts: list[str] | None = None,
    json_output: bool = True,
    main_arg: str = "",
) -> GuiderResult:
    """
    Generic guider command runner — for any whitelisted command not covered by
    the specialized tools above. Blocked commands (kill, exec, LLM-loop) are rejected.

    Args:
        command:     guider sub-command name
        duration:    run duration in seconds (ignored for non-streaming commands)
        interval:    sampling interval in seconds (default 1)
        target:      optional process name or PID to filter (-g)
        input_file:  input file path for offline analysis (-I)
        device_id:   Android device serial
        extra_opts:  list of -q KEY[:VALUE] option strings
        json_output: request JSON output with -J flag (default True)
        main_arg:    positional argument the command itself takes, e.g.
                     "250" (cputest CPU%), "1G" (memtest size),
                     "read:FILE" (iotest path), "tcp:IP:PORT" (nettest target)
    """
    # No pre-check here — adapter.run() already validates against BLOCKED_COMMANDS
    # and CATALOG and returns a proper error envelope (single source of truth,
    # avoids the error-message drift a duplicate check here previously caused).
    meta = CATALOG.get(command)
    result = adapter.run(
        command,
        duration=duration if meta and meta.get("streaming") else None,
        interval=interval,
        target_pid=target or None,
        input_file=input_file or None,
        device_id=device_id or None,
        extra_opts=list(extra_opts or []),
        json_output=json_output,
        main_arg=main_arg or None,
    )
    return _wrap(result)


# ---------------------------------------------------------------------------
# 10. guiderHelp
# ---------------------------------------------------------------------------
@mcp.tool(title="Guider Help")
def guiderHelp(
    query: str = "",
    tool_name: str = "",
) -> dict[str, Any]:
    """
    List available guider commands and their metadata. No subprocess is launched.

    Args:
        query:     keyword to filter commands by name or description
        tool_name: MCP tool name to list (e.g. "bpfTrace"); empty = all tools
    """
    if tool_name:
        # runCommand is a pass-through for any CATALOG command — no dedicated mcp_tool tag
        if tool_name == "runCommand":
            return _wrap({
                "ok": True,
                "tool": "runCommand",
                "description": (
                    "Generic pass-through runner for any command in the CATALOG. "
                    "Accepts any non-blocked command. Use guiderHelp() with no args "
                    "to see all available commands grouped by their primary tool, or "
                    "guiderHelp(query='keyword') to search."
                ),
                "blocked_commands": sorted(BLOCKED_COMMANDS),
                "total_available": len(CATALOG),
            })
        cmds = get_tool_commands(tool_name)
        if not cmds:
            return _wrap({
                "ok": False,
                "error": f"unknown mcp_tool '{tool_name}'",
                "valid_tools": list(MCP_TOOL_NAMES),
            })
        results = {cmd: CATALOG[cmd] for cmd in cmds}
    elif query:
        q = query.lower()
        results = {
            cmd: meta
            for cmd, meta in CATALOG.items()
            if q in cmd or q in meta.get("description", "").lower()
        }
    else:
        # Return summary grouped by mcp_tool (single source of truth — CATALOG)
        return _wrap({
            "ok": True,
            "total_commands": len(CATALOG),
            "mcp_tools": get_all_tool_commands(),
            "usage": (
                "Call guiderHelp(tool_name='bpfTrace') to list BPF commands, "
                "or guiderHelp(query='tcp') to search by keyword."
            ),
        })

    return _wrap({
        "ok": True,
        "count": len(results),
        "commands": {
            cmd: {k: v for k, v in {
                "description": meta["description"],
                "requires_root": meta["requires_root"],
                "streaming": meta["streaming"],
                "default_duration": meta.get("default_duration", ""),
                "mcp_tool": meta["mcp_tool"],
                "main_arg_name": meta.get("main_arg_name", ""),
                "main_arg_desc": meta.get("main_arg_desc", ""),
                "examples": meta.get("examples", []),
            }.items() if v != ""}
            for cmd, meta in results.items()
        },
    })


# ---------------------------------------------------------------------------
# Patch tool docstrings with live command lists from the CATALOG (single
# source of truth) instead of hand-maintained text, which has drifted before,
# THEN register each function as an MCP tool. Order matters: MCPServer's
# Tool.from_function() snapshots fn.__doc__ into an immutable Tool.description
# at decoration time, so decorating before patching would freeze the
# <<COMMANDS>> placeholder forever (confirmed live with the installed mcp
# package — this was a real no-op bug, not just a style nit). Patching first
# and decorating via a plain call afterward keeps a single docstring source
# while ensuring the registered description matches it exactly.
# ---------------------------------------------------------------------------
_DOCSTRING_PATCH_TOOLS = (
    systemMonitor, bpfTrace, ftraceProfile, networkTrace,
    androidPerf, memoryAnalyze, visualize, logAnalyze,
)
_TOOL_TITLES: dict[str, str] = {
    "systemMonitor": "System Monitor",
    "bpfTrace": "BPF Tracing",
    "ftraceProfile": "Ftrace Profiling",
    "networkTrace": "Network Tracing",
    "androidPerf": "Android Performance",
    "memoryAnalyze": "Memory Analysis",
    "visualize": "Visualization",
    "logAnalyze": "Log Analysis",
}
for _tool_func in _DOCSTRING_PATCH_TOOLS:
    _tool_name = _tool_func.__name__
    _commands_str = ", ".join(sorted(get_tool_commands(_tool_name)))
    _tool_func.__doc__ = _tool_func.__doc__.replace("<<COMMANDS>>", _commands_str)
    globals()[_tool_name] = mcp.tool(title=_TOOL_TITLES[_tool_name])(_tool_func)

# Defensive backstop: check what MCPServer actually registered, not just the
# patched __doc__ — a __doc__-only check is structurally blind to the
# decoration-order bug above (the __doc__ can look correct even when the
# frozen Tool.description still has the placeholder). Safe to call
# asyncio.run() here: this runs at import time, before mcp.run() starts an
# event loop in the __main__ block below.
async def _verify_registered_descriptions():
    _registered = {t.name: t for t in await mcp.list_tools()}
    for _tool_func in _DOCSTRING_PATCH_TOOLS:
        _tool_name = _tool_func.__name__
        _tool = _registered.get(_tool_name)
        _desc = _tool.description if _tool else ""
        if not _tool:
            logger.warning("docstring: %s not found in registered tools", _tool_name)
            continue
        if "<<COMMANDS>>" in (_desc or ""):
            logger.warning(
                "docstring: %s registered with unresolved <<COMMANDS>> placeholder",
                _tool_name,
            )
        for _cmd in get_tool_commands(_tool_name):
            if _cmd not in (_desc or ""):
                logger.warning(
                    "docstring: %s missing from %s's registered description",
                    _cmd, _tool_name,
                )

asyncio.run(_verify_registered_descriptions())


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    mcp.run(transport="stdio")
