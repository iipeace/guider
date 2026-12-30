# Guider MCP Tools (AI Coding Tool Integration)

10 MCP tools are implemented in `mcp/guider-mcp.py`.
Claude Code connects automatically via `.mcp.json`.

## How to Use — Just Type a Prompt

**No special syntax is needed.** Type a natural language request and Claude will
automatically call the right guider tool.

Examples:
```
"Show me current system performance overview"
"Show me the hottest CPU threads right now"
"Find kernel-level on-CPU hotspots for 10 seconds"
"Check for duplicate memory mappings"
"Stream kernel messages for 5 seconds"
"List all BPF tracing commands"
"Capture a perfetto trace on Android device <YOUR_DEVICE_SERIAL>"
```

The MCP server starts automatically when Claude Code opens this project (via `.mcp.json`)
and stays alive for the whole session. You never start or stop it manually.

## Analysis Guidelines

When analyzing `top` output, always report in this order:

**1. PSI — identifies the bottleneck resource**
```
PSI cpu.some    > 10%  → CPU contention
PSI memory.some >  1%  → memory pressure
PSI io.some     >  5%  → I/O bottleneck
```

**2. CPU** — total%, user%, kernel%, idle%

**3. Memory** — available, anon(used), cache, swap usage

**4. I/O & Disk** — block read/write MB, iowait%, per-process I/O
- With root: pass `target="bd"` (maps to `-e bd`) to see per-storage-device
  availability and per-process I/O sizes
  ```
  systemMonitor("top", duration=3)               # basic (no root needed)
  systemMonitor("top", duration=3, target="bd")  # root: per-device + per-process I/O
  ```

**5. Top processes** — by CPU%, then by RSS

## What Happens Under the Hood

```
Your prompt
  → Claude picks the right tool (e.g. systemMonitor, bpfTrace)
  → guider-mcp.py receives the call
  → GuiderAdapter runs: python3 guider.py CMD -i 1 -R 5s -J
  → JSON envelope returned: { "ok": true, "data": [...], ... }
  → Claude interprets data and answers in natural language
```

## Quick Tool Reference

```
guiderHelp(query="tcp")                    # search commands by keyword
guiderHelp(tool_name="bpfTrace")           # list commands for a tool
systemMonitor("top", duration=3)           # process-level overview
systemMonitor("ttop", duration=3)          # thread-level drill-down
bpfTrace("bpfstacktop", duration=10)       # on-CPU kernel stack sampling
bpfTrace("bpftop", func_name="do_sys_open", duration=5)  # per-function call count
bpfTrace("bpftop", func_name="do_sys_open", duration=5, extra_opts=["FENTRY"])  # fentry/fexit instead of kprobe, kprobe fallback
memoryAnalyze("checkdup")                  # detect duplicate memory mappings
androidPerf("perfetto", device_id="<YOUR_DEVICE_SERIAL>", extra_opts=["PERF:5s"])
logAnalyze("logkmsg", duration=5)          # kernel message streaming
networkTrace("pcaptop", input_file="cap.pcap", extra_opts=["PAYLOADSIZE:0"])  # offline pcap/pcapng flows, payloads hidden
networkTrace("pcaptop", duration=5, extra_opts=["IFACE:eth0"])  # live capture (root or CAP_NET_RAW)
runCommand("printevent", extra_opts=["SINCE:1h"])  # crash/ANR/OOM/panic events of the last hour
visualize("drawflame", input_file="stacks.out")  # flame graph
visualize("drawflamediff", input_files=["a.out", "b.out"])  # multi-file; result.output_files lists the graphs
visualize("drawflame", input_file="stacks.out", report=True)  # call tree as JSON in result.report
```

## 10 MCP Tools

| Tool | Key Commands | Notes |
|------|-------------|-------|
| `systemMonitor` | top/ttop/mtop/vtop/disktop/irqtop/oomtop | no root required |
| `bpfTrace` | bpfstacktop/bpfsyscalltop/bpfbinderlat/bpfrunqtop | root/CAP_BPF, kernel≥5.8 |
| `ftraceProfile` | trtop/btop/ktop/funcrec | root, kernel≥4.4, max 1 concurrent |
| `networkTrace` | bpftcpretrans/bpftcplife/bpfdroptop/bpftcplat/pcaptop | root required (pcaptop: only for live capture; input_file reads a pcap/pcapng without root) |
| `androidPerf` | perfetto/bdtop/andtop/hprof/cantop | adb required |
| `memoryAnalyze` | checkdup/leaktop/oomtop/vtop/dump | - |
| `visualize` | drawflame/drawcpu/drawscatter/drawhist/drawlat/drawbug | input_file (or input_files for multi-file draw commands) required |
| `logAnalyze` | logkmsg/logdlt/logjrl/convlog | - |
| `runCommand` | any whitelisted command | blocked: kill/exec/LLM-loop |
| `guiderHelp` | command catalog | no subprocess |

## Blocked Commands

Enforced in `mcp/guider_catalog.py`. Two separate sets — full lists there, this is a summary:

```
# BLOCKED_COMMANDS — guider.py top-level commands rejected outright
kill, tkill, freeze, pause, hook, cgroup, swapout, limitcpu, limitcpuset,
limitcpuw, limitmem, limitmemsoft, limitpid, limitread, limitwrite, setafnt,
setcpu, setsched, setprop, sysrq, exec, rlimit, remote, ask, chat, embed, rag,
cmdtest, server, cli, fserver, hserver, send, event, start, stop, mount, umount
# (askai/askrun/aiperiodic are listed here too, but they're -q option keys,
# not real guider.py commands — the actual gate for them is BLOCKED_OPTS below)

# BLOCKED_OPTS — "-q KEY[:VALUE]" option keys stripped from otherwise-allowed
# commands (enforced by guider_adapter.py's _filter_opts())
ASKAI, ASKRUN, AIPERIODIC, LLMPROVIDER, LLMMODEL,   # LLM loop
EXITCMD, PRINTCMD,                                   # command execution
DUPOUTPATH, OUTFILEUSER, OUTFILEPERM,                # file manipulation
RUNCMDLIST, EVENTCMD, GUIDERCMD, WATCHLOGCMD,        # arbitrary process/cmd exec
REGSIGCMD                                            # signal-triggered event-cmd
                                                      # (meta-gateway — see code comment)
PCAPSAVE, PCAPMAXMB                                  # pcaptop pcap file writer
```

`-q FENTRY` (opt-in, `extra_opts=["FENTRY"]`): bpftop/bpflattop/bpfsnoop/bpfkleaktop/bpfdroptop/bpfcachetop/
bpftcplat/bpflocktop/bpfbinder* and the eBPF threshold FUNCCOUNT/FUNCLAT/FUNCDATA attach as fentry/fexit
(BPF trampoline) instead of kprobe/kretprobe. Nothing changes without it. When the kernel or BTF cannot do it
(no BTF, function not in BTF, `CONFIG_FUNCTION_TRACER` off, ENOTSUPP) the command falls back to kprobe by itself
and prints a `[WARN] ... FENTRY is unavailable ... falling back to kprobe` line (also on stderr with `-J`). A cause
that holds for the whole kernel is told once, one about a function (not in BTF, other prototype) once per function.
The first kernel stack frame can differ from kprobe by one frame. uprobe, XDP, LSM, hardware breakpoints and
tracepoint-based commands are not affected.

pcaptop payload warning: pcaptop shows a `tcpdump -X` style dump of the last packet with payload of
each flow (from the IP header to PAYLOADSIZE bytes after the TCP/UDP header, default 64, max 1500;
a flow without payload, e.g. pure ACKs, shows the headers of its last packet).
Payloads can contain passwords, tokens and other private data, and the
result enters the AI conversation as is. MCP does not limit PAYLOADSIZE (same as the CLI); pass
`extra_opts=["PAYLOADSIZE:0"]` when payloads are not needed. `-q PCAPSAVE` is not available
through MCP.

## First-Time Setup

```bash
pip install mcp               # required for guider-mcp.py
# Restart Claude Code after installing
# Verify: type /mcp — "guider" should appear in the list
```

## File Layout

- MCP server: `mcp/guider-mcp.py`
- Adapter: `mcp/guider_adapter.py`
- Command catalog: `mcp/guider_catalog.py`
- Claude Code config: `.mcp.json`
- REST API: `openapi/guider-rest.py`
- OpenAI function definitions: `openapi/function_definitions_openai.json`
- Full integration guide: `mcp/AI_INTEGRATION.md`
