"""
guider_catalog.py — Command metadata catalog for Guider MCP integration.

Each entry defines execution constraints, output type, and MCP tool mapping.
"""

from __future__ import annotations

import os

# ---------------------------------------------------------------------------
# Schema fields:
#   requires_root   bool   — needs CAP_SYS_ADMIN / CAP_BPF / root
#   output_type     str    — "json" | "text" | "file"
#   streaming       bool   — True = infinite loop; adapter MUST add -R Ns
#   default_duration str   — default -R value for streaming commands
#   min_kernel      str    — minimum Linux kernel version ("" = any)
#   mcp_tool        str    — which of the 10 MCP tools handles this command
#   semaphore       bool   — True = tracefs; max 1 concurrent
#   android_only    bool   — requires Android/adb
#   description     str    — one-line description
#   examples        list   — usage examples
# ---------------------------------------------------------------------------

CATALOG: dict = {
    # ------------------------------------------------------------------ #
    #  systemMonitor                                                       #
    # ------------------------------------------------------------------ #
    "top": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "System-wide CPU/memory/IO top monitor",
        "examples": ["guider top", "guider top -i 1 -R 5s -J"],
    },
    "ttop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "Thread-level CPU top monitor",
        "examples": ["guider ttop", "guider ttop -i 1 -R 5s"],
    },
    "atop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "App-level resource monitor",
        "examples": ["guider atop"],
    },
    "mtop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "Memory usage top monitor",
        "examples": ["guider mtop"],
    },
    "vtop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "Virtual memory top monitor",
        "examples": ["guider vtop"],
    },
    "wtop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "Wait/blocked state thread monitor",
        "examples": ["guider wtop"],
    },
    "ftop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "File descriptor top monitor",
        "examples": ["guider ftop"],
    },
    "ntop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "networkTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Network usage top monitor",
        "examples": ["guider ntop"],
    },
    "disktop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "Disk I/O top monitor",
        "examples": ["guider disktop"],
    },
    "irqtop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "IRQ usage top monitor",
        "examples": ["guider irqtop"],
    },
    "swaptop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "Swap usage top monitor",
        "examples": ["guider swaptop"],
    },
    "slabtop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "Kernel slab allocator top monitor",
        "examples": ["guider slabtop"],
    },
    "kstop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "",
        "mcp_tool": "ftraceProfile",
        "semaphore": False,
        "android_only": False,
        "description": (
            "Kernel call-stack sampler for a specific thread via ptrace + /proc/<pid>/stack polling "
            "(Debugger mode=\"kernel\", NOT ftrace despite the ftraceProfile grouping — grouped here for "
            "consistency with sibling ptrace-based commands btop/systop). Root is required only when "
            "attaching to an already-running -g <TID|COMM>; launching its own child command does not "
            "require root"
        ),
        "examples": ["guider kstop -g <pid>", "guider kstop -g 1234 -T 1ms -i 2 -R 1m"],
    },
    "stacktop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "Stack usage top monitor",
        "examples": ["guider stacktop"],
    },
    "ctop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "Monitor system resources against thresholds from a config file (-C guider.conf): cpu/mem/io/psi/fd/etc. polled items, eBPF items (RUNQLAT/BLKLAT/FUNCCOUNT/FUNCLAT/FUNCDATA, root required) and event-driven log/func/fdtrace watchers that run as child processes. Entries marked apply:true run their commands (SAVE, etc.) when triggered. For per-cgroup resource usage use cgtop",
        "examples": ["guider ctop -C guider.conf"],
    },
    "cgtop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "Cgroup top monitor",
        "examples": ["guider cgtop"],
    },
    "contop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "Container top monitor",
        "examples": ["guider contop"],
    },
    "oomtop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "OOM candidate top monitor",
        "examples": ["guider oomtop"],
    },
    "pytop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "Python process top monitor",
        "examples": ["guider pytop"],
    },
    "rtop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "systemMonitor",
        "semaphore": False,
        "android_only": False,
        "description": "Remote system top monitor (via hserver)",
        "examples": ["guider rtop"],
    },
    "bpfsigtop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "BPF signal attribution top: aggregate signal delivery per (sig, sender, target, si_code) tuple. -q options: SIGFILTER, IGNORESELF, KEEPCOMM (keep names of processes that exit before the read)",
        "examples": ["guider bpfsigtop", "guider bpfsigtop -q SIGFILTER:9", "guider bpfsigtop -q IGNORESELF", "guider bpfsigtop -q KEEPCOMM"],
    },
    "dbustop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "networkTrace",
        "semaphore": False,
        "android_only": False,
        "description": "D-Bus message top monitor",
        "examples": ["guider dbustop"],
    },

    # ------------------------------------------------------------------ #
    #  bpfTrace                                                            #
    # ------------------------------------------------------------------ #
    "bpftop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Per-TID BPF function call count (delta/interval). -q FENTRY attaches via fentry/fexit (BPF trampoline) instead of kprobe/kretprobe and falls back to kprobe per function when the kernel or BTF does not support it (a one-line warning names the function); the first kernel stack frame can differ from kprobe; ARGnHIST needs the function to have n arguments",
        "main_arg_name": "func_name",
        "main_arg_desc": "kernel function to trace (e.g. 'do_sys_openat2')",
        "examples": ["guider bpftop do_sys_openat2", "guider bpftop -q LAT", "guider bpftop do_sys_openat2 -q FENTRY"],
    },
    "bpfsnoop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Real-time per-function call stream via BPF perf ring buffer; "
        "also supports live open-fd count (FDCOUNT), fd-count threshold "
        "filtering (FDCNTFILTER), full fd+path listing (FDLIST), in-kernel "
        "syscall-number filtering (SYSCALLFILTER), and process-name filtering "
        "by the target's own comm (PROCCOMMFILTER, unlike -g's per-thread match; "
        "prefix a pattern with '!' to exclude a process instead of including it). -q RINGPAGES:<N> sets the perf ring buffer pages per CPU (power of two, default 64); an 'events lost' warning means it should be enlarged. -q FENTRY attaches via fentry/fexit (BPF trampoline) instead of kprobe/kretprobe and falls back to kprobe per function when the kernel or BTF does not support it (a one-line warning names the function); the first kernel stack frame can differ from kprobe; a function with less than 5 arguments shows 0 for the missing ones. For a kernel function (kprobe/fentry) the calls made by guider itself are dropped in the BPF program (they feed back into the traced function and flood the ring buffer); -q INCLUDESELF keeps them",
        "main_arg_name": "func_name",
        "main_arg_desc": "kernel function to trace (e.g. 'do_sys_openat2')",
        "examples": [
            "guider bpfsnoop do_sys_openat2",
            "guider bpfsnoop do_sys_openat2 -q FENTRY",
            "guider bpfsnoop raw_syscalls/sys_exit -q "
            "\"TRACEPOINT,SYSCALLFILTER:openat,ARG2FDNO,FDCOUNT,FDCNTFILTER:>999\"",
            "guider bpfsnoop raw_syscalls/sys_exit -q "
            "\"TRACEPOINT,SYSCALLFILTER:openat,PROCCOMMFILTER:system_server,"
            "FDCOUNT,FDCNTFILTER:>999\"",
        ],
    },
    "bpfstacktop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "CPU on-stack sampler at 99Hz (SW_CPU_CLOCK). -q options: FREQ:<HZ>, ADDUSERSTACK, FUNCONLY (merge the samples of one function: remove +0x<offset> of the leaf), NOIDLE (drop the idle task samples), EVENT:page-fault-major (any other value is ignored with a warning), OFFCPU, DRAWFLAME, BPFSTATS",
        "examples": ["guider bpfstacktop", "guider bpfstacktop -q FUNCONLY"],
    },
    "bpfwaittop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Off-CPU blocked stack sampler via sched_switch tracepoint",
        "examples": ["guider bpfwaittop"],
    },
    "bpfexectop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "4.9",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "exec() call count top per process via sched_process_exec tracepoint",
        "examples": ["guider bpfexectop", "guider bpfexectop -R 60"],
    },
    "bpfexecsnoop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "4.9",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Real-time exec() event stream (TIME|PROCESS(PID)|PARENT(PPID)|FILENAME) via perf ring buffer. -q ARGV adds the ARGS column read by BPF at the entry of execve/execveat (works for programs that end immediately, kernel 5.5+; uses raw_syscalls/sys_enter when syscalls/sys_enter_execve is missing, e.g. Android kernels without CONFIG_FTRACE_SYSCALLS; FILENAME is shortened to 30 characters; -q ARGNUM:<N> and -q ARGLEN:<N> set the count and bytes of the arguments, default 8 x 32, at most 384 bytes; when only one is given the other is reduced to fit). -q RINGPAGES:<N> sets the perf ring buffer pages per CPU (power of two, default 64); an 'events lost' warning means it should be enlarged",
        "examples": [
            "guider bpfexecsnoop",
            "guider bpfexecsnoop -R 30",
            "guider bpfexecsnoop -q ARGV",
        ],
    },
    "bpfmmaptop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "4.9",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Anonymous mmap() allocation top per process (outstanding/total bytes) via eBPF. -q options: ADDUSERSTACK, SHOWADDR, MINTHRESH",
        "examples": ["guider bpfmmaptop", "guider bpfmmaptop -q ADDUSERSTACK -H 1"],
    },
    "bpfheaptop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.5",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": (
            "Heap allocation top (malloc/calloc/realloc/free) via eBPF uprobes on libc — NOT tracepoint-based; "
            "resolves libc.so path from /proc/self/maps and attaches uprobes to malloc/calloc/realloc/memalign/"
            "free symbol offsets; uses probe_read_kernel (kernel 5.5+). -q options: ADDUSERSTACK, ADDMMAP, SHOWADDR, MINTHRESH"
        ),
        "examples": ["guider bpfheaptop", "guider bpfheaptop -q ADDUSERSTACK"],
    },
    "bpfiotop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "4.9",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Per-process file I/O top (read/write bytes, avg latency) via sys_enter/exit_read/write tracepoints (read/write syscalls only by default; add -q ALLRW to also count pread64/readv/preadv/preadv2 and pwrite64/writev/pwritev/pwritev2; processes that end inside the interval show as ? unless -q KEEPCOMM records their names at fork/exec; -q ADDPPID adds the parent comm and PID). -q SHOWFD gives one row per process and fd with its path (the CLI option -a also lifts the 20-row limit; -a and -Q are not passed by the MCP tool). -q KEEPNAME records the file name of each fd at open time in the kernel, so the FILENAME of a process that already exited is not empty. -q options: SHOWFD, READONLY, WRITEONLY, ALLRW, KEEPCOMM, KEEPNAME, ADDPPID, IOURING",
        "examples": ["guider bpfiotop", "guider bpfiotop -i 3 -R 60", "guider bpfiotop -q ALLRW -i 3 -R 30", "guider bpfiotop -q KEEPCOMM,ADDPPID -i 3 -R 30", "guider bpfiotop -q SHOWFD,KEEPNAME,KEEPCOMM -i 3 -R 30"],
    },
    "bpfblktop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Block I/O latency attribution via block_rq_issue/complete. -q options: DEVFILTER:<device> (a /dev/<name> node), ELAPFILTER, PROCCOMMFILTER, ADDUSERSTACK, DRAWFLAME",
        "examples": ["guider bpfblktop"],
    },
    "bpfrunqtop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Runqueue latency histogram via sched_wakeup+sched_switch. -q options: PERCORE (per-CPU histograms, -J adds cpuHistogram), SHOWLOAD, MIGRATION, MIGRATIONCORE, AMDAHL, ELAPFILTER, PRINTSUMMARY (final summary without -o), BPFSTATS",
        "examples": ["guider bpfrunqtop", "guider bpfrunqtop -q PERCORE"],
    },
    "bpfrestop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": (
            "Unified per-process/thread top: on-CPU%, runqueue latency, VFS read/write bytes, "
            "block I/O wait latency, and a derived OTHER_WAIT residual, via eBPF"
        ),
        "examples": ["guider bpfrestop", "guider bpfrestop -e t -R 30"],
    },
    "bpfreclaimtop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Memory direct reclaim latency per stack via mm_vmscan tracepoints",
        "examples": ["guider bpfreclaimtop"],
    },
    "bpftcpretrans": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "networkTrace",
        "semaphore": False,
        "android_only": False,
        "description": "TCP retransmit attribution per flow via tcp_retransmit_skb. -q RINGPAGES:<N> sets the perf ring buffer pages per CPU (power of two, default 64); an 'events lost' warning means it should be enlarged",
        "examples": ["guider bpftcpretrans"],
    },
    "bpfdroptop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "networkTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Packet drop attribution by kernel stack via kfree_skb kprobe. -q FENTRY attaches via fentry/fexit (BPF trampoline) instead of kprobe/kretprobe and falls back to kprobe per function when the kernel or BTF does not support it (a one-line warning names the function); the first kernel stack frame can differ from kprobe (applies to the sock_init_data/sk_free helpers)",
        "examples": ["guider bpfdroptop", "guider bpfdroptop -q FENTRY"],
    },
    "bpftcplat": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "networkTrace",
        "semaphore": False,
        "android_only": False,
        "description": "TCP RTT latency histogram (ns, log2 buckets) via tcp_probe tracepoint; -q TRACKCONN streams tcp_v4_connect latency (kprobe, or fentry/fexit with -q FENTRY). -q RINGPAGES:<N> sets the perf ring buffer pages per CPU (power of two, default 64); an 'events lost' warning means it should be enlarged",
        "examples": ["guider bpftcplat"],
    },
    "bpfudptop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "4.9",
        "mcp_tool": "networkTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Per-process UDP traffic top (TX/RX bytes and packets) via sendto/recvfrom tracepoints",
        "examples": ["guider bpfudptop", "guider bpfudptop -i 3 -R 60"],
    },
    "bpfudpsnoop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "4.9",
        "mcp_tool": "networkTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Real-time UDP sendto event stream (TIME|PROCESS(PID)|LEN|DPORT|SOCKFD|DNS) via perf ring buffer; decodes DNS query names (sendto, plus sendmsg/sendmmsg for DNS only; first 48 payload bytes, long names end with [...]); -q DNSONLY shows only DNS queries, -q NODNS hides them. -q RINGPAGES:<N> sets the perf ring buffer pages per CPU (power of two, default 64); an 'events lost' warning means it should be enlarged",
        "examples": [
            "guider bpfudpsnoop",
            "guider bpfudpsnoop -q DNSONLY -R 30",
            "guider bpfudpsnoop -q DNSONLY -g chrome -R 30",
        ],
    },
    "bpflocktop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Futex/lock contention latency per stack via futex_wait kprobe (user-space mutex/condvar; kernel locks are not covered). -q options: ADDLOCKADDR (group by lock address; with ADDUSERSTACK each address also shows the user stack of its longest waiter), ADDUSERSTACK, ELAPFILTER, PROCCOMMFILTER, DRAWFLAME, FENTRY (attach via fentry/fexit BPF trampoline instead of kprobe; falls back to kprobe if unavailable; kernel stacks then start at do_futex)",
        "examples": ["guider bpflocktop", "guider bpflocktop -q FENTRY"],
    },
    "bpfbinderlat": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": True,
        "description": "Binder caller blocking latency + kernel/user stack. -q FENTRY attaches binder_ioctl (entry + return) via fentry/fexit BPF trampoline instead of kprobe/kretprobe, falling back to kprobe if unavailable; -q SHOWINTERFACE reads the interface of a transaction via binder_transaction (kprobe, or fentry with -q FENTRY, which needs 4 or more arguments)",
        "examples": ["guider bpfbinderlat", "guider bpfbinderlat -q FENTRY"],
    },
    "bpfbindersnoop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": True,
        "description": "Real-time Binder transaction stream via binder_transaction tracepoint. -q RINGPAGES:<N> sets the perf ring buffer pages per CPU (power of two, default 64); an 'events lost' warning means it should be enlarged. -q SHOWINTERFACE reads the interface of a transaction via binder_transaction (kprobe, or fentry with -q FENTRY, which needs 4 or more arguments)",
        "examples": ["guider bpfbindersnoop", "guider bpfbindersnoop -q SHOWINTERFACE,FENTRY"],
    },
    "bpfbinderpool": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": True,
        "description": "Binder thread pool sync/async utilization monitor. -q SHOWINTERFACE reads the interface of a transaction via binder_transaction (kprobe, or fentry with -q FENTRY, which needs 4 or more arguments)",
        "examples": ["guider bpfbinderpool"],
    },
    "bpfsyscalltop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Per-syscall latency stats (elapsed/count/err/min/max/avg)",
        "examples": ["guider bpfsyscalltop"],
    },
    "bpfsyscallsnoop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Real-time per-syscall event stream with arguments. -q RINGPAGES:<N> sets the perf ring buffer pages per CPU (power of two, default 64); an 'events lost' warning means it should be enlarged",
        "examples": ["guider bpfsyscallsnoop", "guider bpfsyscallsnoop -q ADDUSERSTACK"],
    },
    "bpfpkttop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "networkTrace",
        "semaphore": False,
        "android_only": False,
        "description": "XDP top network flows: per-5-tuple pkt/byte delta per interval",
        "examples": ["guider bpfpkttop"],
    },
    "bpfpktsnoop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "networkTrace",
        "semaphore": False,
        "android_only": False,
        "description": "XDP packet stream: real-time per-packet metadata. -q RINGPAGES:<N> sets the perf ring buffer pages per CPU (power of two, default 64); an 'events lost' warning means it should be enlarged",
        "examples": ["guider bpfpktsnoop"],
    },
    "bpfnetlat": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "networkTrace",
        "semaphore": False,
        "android_only": False,
        "description": "XDP→socket receive latency histogram",
        "examples": ["guider bpfnetlat"],
    },
    "pcaptop": {
        # Offline (input_file) needs no privilege; only the live capture needs root/CAP_NET_RAW. requires_root stays
        # False because the adapter's pre-flight check would otherwise refuse the offline use for a non-root server.
        # A live run without the privilege fails with guider's own clear error.
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "",
        "mcp_tool": "networkTrace",
        "semaphore": False,
        "android_only": False,
        "description": (
            "Top network flows (per direction 5-tuple: pkts/bytes per window, IPv4/IPv6, TCP/UDP/ICMP) from a live "
            "AF_PACKET capture (needs root or CAP_NET_RAW) or, with input_file, from a pcap/pcapng file "
            "(optionally gzip/xz compressed; no privilege needed; with a file, duration is how many seconds of the "
            "file's packet time are analysed from its first packet, so raise duration (max 300) and interval for a "
            "longer capture). Shows the last packet with payload of each flow: a one-line L7 summary (DNS, HTTP/1.x, "
            "TLS SNI) if decoded, then a 'tcpdump -X' style hex+ASCII dump that starts at the IP header (a flow without "
            "payload, e.g. pure ACKs, shows the headers of its last packet). "
            "-q options: IFACE:<name> (live, default all interfaces), PAYLOADSIZE:<N> (L4 payload bytes dumped after "
            "the TCP/UDP header, per flow, default 64, max 1500, 0 hides the dump; a packet without payload dumps its whole headers), SNOOP (one record per packet instead of per-flow "
            "statistics), TOPN:<N> (rows per window, default 20), PROTO:<name|num>, PORT:<num>, HOST:<prefix>, "
            "NOPROCMAP (live: skip the port to process lookup). WARNING: payloads can contain passwords, tokens and "
            "other private data, and the whole result enters the AI conversation as is; use PAYLOADSIZE:0 when "
            "payloads are not needed. -q PCAPSAVE/PCAPMAXMB (writing a pcap file) are not available through MCP"
        ),
        "examples": [
            "guider pcaptop",
            "guider pcaptop -I capture.pcap",
            "guider pcaptop -q IFACE:eth0,PAYLOADSIZE:0",
            "guider pcaptop -q SNOOP,PORT:53",
        ],
    },
    "bpfwatch": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "HW watchpoint streaming via perf ring buffer. -q RINGPAGES:<N> sets the perf ring buffer pages per CPU (power of two, default 64); an 'events lost' warning means it should be enlarged",
        "main_arg_name": "addr",
        "main_arg_desc": "memory address to watch (e.g. '0xffff80001234abcd')",
        "examples": ["guider bpfwatch <addr>"],
    },
    "bpfwatchtop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "HW watchpoint access top monitor",
        "main_arg_name": "addr",
        "main_arg_desc": "memory address to watch (e.g. '0xffff80001234abcd')",
        "examples": ["guider bpfwatchtop <addr>"],
    },
    "bpfwqtop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Workqueue task latency top monitor",
        "examples": ["guider bpfwqtop"],
    },
    "bpfcachetop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Page cache hit/miss top monitor. -q options: HIT, MISS, DIRTY (select counters), -H <depth> for call stacks. -q FENTRY attaches via fentry/fexit (BPF trampoline) instead of kprobe/kretprobe and falls back to kprobe per function when the kernel or BTF does not support it (a one-line warning names the function); the first kernel stack frame can differ from kprobe; the first symbol of each event that is in BTF is used",
        "examples": ["guider bpfcachetop", "guider bpfcachetop -q FENTRY"],
    },
    "bpfkleaktop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Kernel memory leak detection top via __kmalloc/kfree kprobes. -q ACCU reads commands from stdin and is meant for an interactive terminal only (do not use it through MCP). -q FENTRY attaches via fentry/fexit (BPF trampoline) instead of kprobe/kretprobe and falls back to kprobe per function when the kernel or BTF does not support it (a one-line warning names the function); the first kernel stack frame can differ from kprobe; __kmalloc and kfree are switched independently",
        "examples": ["guider bpfkleaktop", "guider bpfkleaktop -q FENTRY"],
    },
    "bpflsmopen": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "LSM hook open event monitor. -q RINGPAGES:<N> sets the perf ring buffer pages per CPU (power of two, default 64); an 'events lost' warning means it should be enlarged",
        "examples": ["guider bpflsmopen"],
    },
    "bpfprogtop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "BPF program runtime monitoring (all loaded programs)",
        "examples": ["guider bpfprogtop"],
    },
    "irqlattop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "bpfTrace",
        "semaphore": False,
        "android_only": False,
        "description": "Per-IRQ handler latency histograms via tracepoints",
        "examples": ["guider irqlattop"],
    },

    # ------------------------------------------------------------------ #
    #  ftraceProfile                                                       #
    # ------------------------------------------------------------------ #
    "trtop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "ftraceProfile",
        "semaphore": False,
        "android_only": False,
        "description": (
            "Process-tree top (SysMgr.doPstree(), NOT ftrace/tracefs despite the "
            "ftraceProfile grouping and its 'tr' prefix — grouped here for consistency "
            "with sibling tree/function-top commands). Reads /proc only; no root or "
            "tracefs/debugfs access of any kind"
        ),
        "examples": ["guider trtop", "guider trtop \"a.out\""],
    },
    "tptop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "4.4",
        "mcp_tool": "ftraceProfile",
        "semaphore": True,
        "android_only": False,
        "description": "Tracepoint top monitor",
        "examples": ["guider tptop"],
    },
    "bpfmarktop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "5.8",
        "mcp_tool": "ftraceProfile",
        "semaphore": True,
        "android_only": False,
        "description": "BPF mark-based profiling top",
        "examples": ["guider bpfmarktop"],
    },
    "funcrec": {
        "requires_root": True,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "4.4",
        "mcp_tool": "ftraceProfile",
        "semaphore": True,
        "android_only": False,
        "description": "Function call recording via ftrace function_graph",
        "examples": ["guider funcrec -g task_name"],
    },
    "btop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "ftraceProfile",
        "semaphore": True,
        "android_only": False,
        "description": (
            "Break/function-call top for a specific thread via ptrace (Debugger mode=\"break\", "
            "NOT ftrace despite the ftraceProfile grouping — grouped here for consistency with "
            "sibling ptrace-based commands kstop/systop). Root is required only when attaching to "
            "an already-running -g <TID|COMM>; launching its own child command does not require root"
        ),
        "examples": ["guider btop -g <pid>", "guider btop -g 1234 -R 1m"],
    },
    "utop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "ftraceProfile",
        "semaphore": False,
        "android_only": False,
        "description": "User-space function top (perf + addr2line)",
        "examples": ["guider utop -g <pid>"],
    },
    "ktop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "4.4",
        "mcp_tool": "ftraceProfile",
        "semaphore": True,
        "android_only": False,
        "description": "Kernel function top via ftrace",
        "examples": ["guider ktop"],
    },
    "pmutop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "ftraceProfile",
        "semaphore": False,
        "android_only": False,
        "description": "Perf event sampling top",
        "examples": ["guider pmutop"],
    },
    "fperf": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "ftraceProfile",
        "semaphore": False,
        "android_only": False,
        "description": "Function-level perf profiling (requires target via -g <pid>)",
        "examples": ["guider fperf -g <pid>"],
    },
    "utrace": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "ftraceProfile",
        "semaphore": False,
        "android_only": False,
        "description": "User-space call trace recording",
        "examples": ["guider utrace -g <pid>"],
    },
    "strace": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "ftraceProfile",
        "semaphore": False,
        "android_only": False,
        "description": "Trace syscalls for specific threads (ptrace-based, not to be confused with strace(1))",
        "examples": ["guider strace -g a.out -t read", "guider strace -I \"ls -al\" -J"],
    },
    "pytrace": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "ftraceProfile",
        "semaphore": False,
        "android_only": False,
        "description": "Trace Python calls for specific threads (ptrace-based; up to Python 3.x)",
        "examples": ["guider pytrace -g iotop", "guider pytrace iotop -f"],
    },
    "btrace": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "ftraceProfile",
        "semaphore": False,
        "android_only": False,
        "description": "Native function breakpoint tracing via ptrace (INT3), not ftrace",
        "examples": ["guider btrace -g task_name", "guider btrace -I \"ls -al\" -c write -J"],
    },
    "iorec": {
        "requires_root": True,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "4.4",
        "mcp_tool": "ftraceProfile",
        "semaphore": True,
        "android_only": False,
        "description": "Block I/O recording via ftrace",
        "examples": ["guider iorec"],
    },
    "filerec": {
        "requires_root": True,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "ftraceProfile",
        "semaphore": False,
        "android_only": False,
        "description": "Scan currently mapped/page-cached files (not ftrace-based; -c PATH, -r recursive)",
        "examples": ["guider filerec -c /data -r"],
    },
    "genrec": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "ftraceProfile",
        "semaphore": False,
        "android_only": False,
        "description": "Record a system-wide snapshot (process tree, stats; not ftrace-based, no root needed)",
        "examples": ["guider genrec"],
    },
    "rec": {
        "requires_root": True,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "4.4",
        "mcp_tool": "ftraceProfile",
        "semaphore": True,
        "android_only": False,
        "description": "Record thread-level events via ftrace for later analysis with report",
        "examples": ["guider rec -g task_name"],
    },
    "report": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "ftraceProfile",
        "semaphore": False,
        "android_only": False,
        "description": "Analyze/report a .dat file recorded by rec/funcrec/iorec/sysrec/genrec (-I <file>)",
        "examples": ["guider report -I guider.dat"],
    },
    "sysrec": {
        "requires_root": True,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "4.4",
        "mcp_tool": "ftraceProfile",
        "semaphore": True,
        "android_only": False,
        "description": "System call recording via ftrace",
        "examples": ["guider sysrec"],
    },
    "stat": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "ftraceProfile",
        "semaphore": False,
        "android_only": False,
        "description": "Trace PMU stats for specific threads (perf-based; attaching to an existing PID via -g requires root, spawning via -I does not)",
        "examples": ["guider stat -g a.out -J", "guider stat -I \"ls\" -J"],
    },
    "sigtrace": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "ftraceProfile",
        "semaphore": False,
        "android_only": False,
        "description": "Trace signals for specific threads (ptrace-based); -J is not implemented for this command's output, only text/pipe format is produced",
        "examples": ["guider sigtrace -g a.out", "guider sigtrace -I \"ls\""],
    },

    # ------------------------------------------------------------------ #
    #  networkTrace                                                        #
    # ------------------------------------------------------------------ #
    "bpftcplife": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "5.8",
        "mcp_tool": "networkTrace",
        "semaphore": False,
        "android_only": False,
        "description": "TCP connection establishment events (IPv4 only) from inet_sock_set_state; reports connections reaching ESTABLISHED (connect/accept). Close events are not reported. -q RINGPAGES:<N> sets the perf ring buffer pages per CPU (power of two, default 64); an 'events lost' warning means it should be enlarged",
        "examples": ["guider bpftcplife"],
    },

    # ------------------------------------------------------------------ #
    #  androidPerf                                                         #
    # ------------------------------------------------------------------ #
    "sperf": {
        "requires_root": False,
        "output_type": "file",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": "Record CPU-consuming function calls via simpleperf (-g <pid> target; -a system-wide needs root)",
        "examples": ["guider sperf -g <pid> -R 5s"],
    },
    "perfetto": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": "Android Perfetto trace capture and analysis",
        "examples": ["guider perfetto -q PERF:5s", "guider perfetto -I trace.pb"],
    },
    "bdtop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": "Android Binder transaction top monitor",
        "examples": ["guider bdtop"],
    },
    "attop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": "Android ATrace event top monitor",
        "examples": ["guider attop"],
    },
    "gfxtop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": "Android GPU/graphics frame top monitor",
        "examples": ["guider gfxtop"],
    },
    "andtop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": "Android system top monitor",
        "examples": ["guider andtop"],
    },
    "bugrec": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": "Android bug report capture",
        "examples": ["guider bugrec"],
    },
    "mdtop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": "Android media/codec top monitor",
        "examples": ["guider mdtop"],
    },
    "andcmd": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": "Run Android-specific diagnostic commands",
        "main_arg_name": "sub_command",
        "main_arg_desc": (
            "diagnostic sub-command: getselinux, getpkglist, getproclist, "
            "getbinderstats, getappstat, getpkgattr"
        ),
        "examples": ["guider andcmd getselinux", "guider andcmd getpkglist", "guider andcmd getproclist"],
    },
    "hprof": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": "Android Java heap profiling via HPROF",
        "examples": ["guider hprof -g <pid>"],
    },
    "scrcap": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": "Android screen capture",
        "examples": ["guider scrcap"],
    },
    "logand": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": "Write a message to Android logcat (message passed positionally or via -I, NOT -e)",
        "examples": ["guider logand \"hello world\"", "guider logand -I \"hello world\""],
    },
    "lmksnoop": {
        "requires_root": False,
        "output_type": "text",
        "streaming": True,
        "default_duration": "60s",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": "Stream Android LMK (Low Memory Killer) kill events in real-time via lmkd UDS socket",
        "examples": [
            "guider lmksnoop",
            "guider lmksnoop -q SUMMARY",
            "guider lmksnoop -q REASONFILTER:PRESSURE",
        ],
    },
    "cantop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": False,
        "description": "CAN bus signal top monitor",
        "main_arg_name": "iface",
        "main_arg_desc": "CAN interface name (e.g. 'vcan0', 'can0'); leave empty for auto-detect",
        "examples": ["guider cantop vcan0"],
    },
    "cansnoop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": False,
        "description": "CAN bus real-time per-frame streaming",
        "main_arg_name": "iface",
        "main_arg_desc": "CAN interface name (e.g. 'vcan0', 'can0'); leave empty for auto-detect",
        "examples": ["guider cansnoop vcan0"],
    },

    # ------------------------------------------------------------------ #
    #  memoryAnalyze                                                       #
    # ------------------------------------------------------------------ #
    "checkdup": {
        "requires_root": True,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "memoryAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": "Detect duplicate memory mappings across processes",
        "examples": ["guider checkdup", "guider checkdup -q SKIPEXMAPPED"],
    },
    "mem": {
        "requires_root": True,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "memoryAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": "Per-process page-level memory info (requires target via -g <pid>)",
        "examples": ["guider mem -g <pid>"],
    },
    "leaktop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "",
        "mcp_tool": "memoryAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": "User-space memory leak tracking top",
        "examples": ["guider leaktop -g <pid>"],
    },
    "leaktrace": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "memoryAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": "Memory allocation trace for leak analysis",
        "examples": ["guider leaktrace -g <pid>"],
    },
    "mtrace": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "memoryAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": "Memory trace and analysis; -J emits raw per-event JSON only and omits the leak/summary report that non-JSON output includes",
        "examples": ["guider mtrace -g <pid>", "guider mtrace -I \"sleep 1\" -o out -J"],
    },
    "dump": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "memoryAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": "Process memory dump snapshot",
        "examples": ["guider dump -g <pid>"],
    },

    # ------------------------------------------------------------------ #
    #  visualize                                                           #
    # ------------------------------------------------------------------ #
    "draw": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw performance graph from recorded data file",
        "examples": ["guider draw -I report.out"],
    },
    "drawtime": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw a segment timeline (SVG) from a JSON file of timeline events/segments. -q options: FILTER, EVENT, DURATION, DURATIONMIN, TIMEUNIT, CONVGROUP, STROKE, STROKEINTERVAL, STROKEDURATION. For time-series resource graphs use draw/drawcpu/drawmem/drawio",
        "examples": ["guider drawtime timeline.json"],
    },
    "drawcpu": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw CPU usage graph",
        "examples": ["guider drawcpu -I report.out"],
    },
    "drawmem": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw memory usage graph",
        "examples": ["guider drawmem -I report.out"],
    },
    "drawnet": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw network usage graph",
        "examples": ["guider drawnet -I report.out"],
    },
    "drawdisk": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw disk I/O graph",
        "examples": ["guider drawdisk -I report.out"],
    },
    "drawflame": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw an interactive flame graph (SVG) from call-stack data: guider call-stack reports (.out/.out.gz), saved .sample files, or folded stacks (one 'frame1;frame2;frame3 <count>' per line, root first). Pass several files via the visualize MCP tool's input_files list to merge them into one graph. -q options: MINWIDTH:<percent> drops frames narrower than the given percentage of total samples (keeps big graphs small), JSONREPORT with SKIPSVG prints the call tree as JSON instead of an SVG (use visualize(report=True) to get it parsed under data.report), TARGETFUNC/EXCEPTFUNC/TARGETPATH/EXCEPTPATH filters, MAXSAMPLES:<n>, REVERSESTACK, FAIRCOUNT, ADDPROCCOMM, SAVESAMPLE, LIMITDEPTH, DEPTHBT/DEPTHLT, TREE, DRAWBY",
        "examples": ["guider drawflame stacks.out", "guider drawflame a.out b.out -q MINWIDTH:0.01", "guider drawflame stacks.out -q JSONREPORT,SKIPSVG"],
    },
    "drawflamediff": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw differential flame graph between two stack data files given as plain positional args, baseline first (not -q AFTER:...); pass them via the visualize MCP tool's input_files list. Red = increased, blue = decreased, green = unchanged. -q options: SCALESAMPLE normalizes the two sample totals, REVERSEFILE swaps baseline/target, MINDIFF:<percent> ignores changes smaller than the given percentage",
        "examples": ["guider drawflamediff before.out after.out", "guider drawflamediff before.out after.out -q SCALESAMPLE,MINDIFF:0.5"],
    },
    "drawscatter": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw a scatter plot (relative time vs. latency/value) from JSON-lines output of BPF/trace commands recorded with -J (bpfsnoop, bpfsyscallsnoop, bpftcplat, strace, btrace). Several JSONL files can be passed via the visualize MCP tool's input_files list. -q options: YFIELD:<field>, DENSITY (heatmap), MARKOUTLIER, TIMEBUCKET, LOGSCALE, COMMFILTER, NAMEFILTER, COLORBY (default: name), GRIDSIZE, NOPERCENTILE, ASKAI, SAVEDATA",
        "examples": ["guider drawscatter events.jsonl", "guider drawscatter events.jsonl -q DENSITY,LOGSCALE"],
    },
    "drawhist": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw histogram of report statistics; several report files can be merged by passing them via the visualize MCP tool's input_files list. -q TARGETDRAW:\"cpuUsage+mem*\" selects the statistics to draw; also XRANGE, ADDLABEL, EACHFILE",
        "examples": ["guider drawhist guider.out", "guider drawhist a.out b.out"],
    },
    "drawviolin": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw violin plot of report statistics; several report files can be compared by passing them via the visualize MCP tool's input_files list. -q SORT and NOSCATTER adjust the plot",
        "examples": ["guider drawviolin guider.out", "guider drawviolin a.out b.out"],
    },
    "drawstack": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw stacked area chart from data",
        "examples": ["guider drawstack -I data.out"],
    },
    "drawlat": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw a latency histogram with per-comm p50/p90/p99 from JSON-lines output of event-level BPF/trace commands recorded with -J (bpfsnoop, bpfsyscallsnoop, bpftcplat, strace, btrace). Several JSONL files can be passed via the visualize MCP tool's input_files list. -q options: YFIELD:<field>, COMMFILTER, NAMEFILTER, LOGSCALE, BUCKETS, TOPN, COLORBY (default: comm), NOPERCENTILE, SAVEDATA",
        "examples": ["guider drawlat events.jsonl", "guider drawlat events.jsonl -q YFIELD:elapsed_s,LOGSCALE"],
    },

    "drawbug": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Build a single self-contained HTML dashboard (no external reference) from a bugrec result, a .zip file or the extracted directory. A verdict banner (red: serious log events or crash/ANR files; amber: not verified or informational only; green: everything checked, nothing serious) comes first. Sections: summary, top graph (perf_*.out), screenshots and screen info, video player, Crashes & ANRs (the bundle's event/ files, parsed: process, pid, time, signal or subject, top frames), crash/ANR flame graph, log serious events by category and per-level counts, andtop -I log summary, properties, settings, packages and andcmd results; a section is omitted when the bundle has no related file. The output is <input>_bug.html (next to a zip file, or in the -o directory). A video is never embedded: it is copied into <output name>_video/ next to the page and played from there, so move both together. -q options: MAXLOGLINES:<N> (default 300), MAXFILELINES:<N>, MAXEVENTFILES:<N> (default 50), MAXEVENTLINES:<N> (default 500), MAXIMGSIZE:<SIZE> (default 4M), MAXVIDEOSIZE:<SIZE> (copy limit, default 1G), MAXLOGSIZE:<SIZE>, FULLPKGINFO, NOANDTOP, ANDTOPTIMEOUT:<SEC>, BUGSUBTIMEOUT:<SEC>. With visualize(report=True) the machine-readable summary (verdict, device, perf, log counts, events, videos, skipped, sectionsFailed) is returned under `report` and the page is still written (see output_files)",
        "examples": ["guider drawbug guider_bugrec_xxx.zip", "guider drawbug guider_bugrec_xxx.zip -o /tmp -q MAXLOGLINES:1000,FULLPKGINFO"],
    },

    "drawbitmap": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw a page/memory bitmap image from a bitmap file saved with SAVEBITMAP (single input file only)",
        "examples": ["guider drawbitmap bitmap.out"],
    },
    "drawconn": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw a live IPC pipe/socket connection graph for the current system (not file-based; optional positional PID via `target` to focus on one process, e.g. via visualize(target=\"1537\"))",
        "examples": ["guider drawconn", "guider drawconn 1537"],
    },
    "drawpsi": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw PSI (Pressure Stall Information) graph",
        "examples": ["guider drawpsi -I data.out"],
    },
    "drawreq": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw request latency graph",
        "examples": ["guider drawreq -I data.out"],
    },
    "drawrss": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw RSS (Resident Set Size) memory graph",
        "examples": ["guider drawrss -I data.out"],
    },
    "drawdiff": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw diff comparison graph between two or more report files, given as plain positional args or a glob (not -q AFTER:...); pass them via the visualize MCP tool's input_files list. Each file is diffed against the previous one by sample index (the shorter series sets the length)",
        "examples": ["guider drawdiff before.out after.out"],
    },
    "drawdelay": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw scheduling delay graph from recorded data",
        "examples": ["guider drawdelay -I report.out"],
    },
    "drawio": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw block I/O graph from recorded data",
        "examples": ["guider drawio -I report.out"],
    },
    "drawleak": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw memory-leak-highlighted graph from recorded data",
        "examples": ["guider drawleak -I report.out"],
    },
    "drawpri": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw thread priority graph from recorded data",
        "examples": ["guider drawpri -I report.out"],
    },
    "drawvss": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw VSS (Virtual Set Size) memory graph",
        "examples": ["guider drawvss -I report.out"],
    },
    "drawavg": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw averaged CPU+memory graphs across two or more input data files, given as plain positional args (not -q AFTER:...); needs at least 2 files, pass via the visualize MCP tool's input_files list",
        "examples": ["guider drawavg a.out b.out c.out"],
    },
    "drawcpuavg": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw averaged CPU usage graph across two or more input data files, given as plain positional args (not -q AFTER:...); needs at least 2 files, pass via the visualize MCP tool's input_files list",
        "examples": ["guider drawcpuavg a.out b.out c.out"],
    },
    "drawmemavg": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw averaged memory usage graph across two or more input data files, given as plain positional args (not -q AFTER:...); needs at least 2 files, pass via the visualize MCP tool's input_files list",
        "examples": ["guider drawmemavg a.out b.out c.out"],
    },
    "drawvssavg": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw averaged VSS memory graph across two or more input data files, given as plain positional args (not -q AFTER:...); needs at least 2 files, pass via the visualize MCP tool's input_files list",
        "examples": ["guider drawvssavg a.out b.out c.out"],
    },
    "drawrssavg": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Draw averaged RSS memory graph across two or more input data files, given as plain positional args (not -q AFTER:...); needs at least 2 files, pass via the visualize MCP tool's input_files list",
        "examples": ["guider drawrssavg a.out b.out c.out"],
    },
    "convert": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "visualize",
        "semaphore": False,
        "android_only": False,
        "description": "Render a text file as an image (text-to-image; positional FILE arg, not -I)",
        "examples": ["guider convert data.txt"],
    },

    # ------------------------------------------------------------------ #
    #  logAnalyze                                                          #
    # ------------------------------------------------------------------ #
    "logkmsg": {
        "requires_root": False,
        "output_type": "text",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "",
        "mcp_tool": "logAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": "Kernel message log streaming (dmesg-like)",
        "examples": ["guider logkmsg"],
    },
    "logdlt": {
        "requires_root": False,
        "output_type": "text",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "",
        "mcp_tool": "logAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": "DLT (Diagnostic Log and Trace) log streaming",
        "examples": ["guider logdlt"],
    },
    "dlttop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "",
        "mcp_tool": "logAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": (
            "DLT top monitor — aggregated frequency view over a dlt-daemon connection (-X host:port) or local "
            "libdlt.so. guider's internal command table tags this Linux/MacOS only, but the restriction is not "
            "actually enforced on Linux (platform gating is only applied on Windows/MacOS/QNX branches)"
        ),
        "examples": ["guider dlttop", "guider dlttop -X localhost:12345"],
    },
    "logjrl": {
        "requires_root": False,
        "output_type": "text",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "",
        "mcp_tool": "logAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": "Journald log streaming",
        "examples": ["guider logjrl"],
    },
    "logsys": {
        "requires_root": False,
        "output_type": "text",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "",
        "mcp_tool": "logAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": "System log streaming",
        "examples": ["guider logsys"],
    },
    "logtrace": {
        "requires_root": True,
        "output_type": "text",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "4.4",
        "mcp_tool": "ftraceProfile",
        "semaphore": True,
        "android_only": False,
        "description": "ftrace event log streaming",
        "examples": ["guider logtrace"],
    },
    "convlog": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "logAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": "Convert log files to structured format",
        "examples": ["guider convlog -I log.txt"],
    },
    "printand": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "logAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": "Print Android log file (offline; use -I logcat.txt)",
        "examples": ["guider printand -I logcat.txt"],
    },
    "printkmsg": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "logAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": "Print kernel message log file",
        "examples": ["guider printkmsg -I kmsg.txt"],
    },
    "printdlt": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "logAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": "Print DLT log file",
        "examples": ["guider printdlt -I trace.dlt"],
    },
    "printjrl": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "logAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": "Print journald log file",
        "examples": ["guider printjrl -I journal.log"],
    },
    "printtrace": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "logAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": "Print trace file",
        "examples": ["guider printtrace -I trace.out"],
    },
    "printsyslog": {
        "requires_root": True,
        "output_type": "text",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "",
        "mcp_tool": "logAnalyze",
        "semaphore": False,
        "android_only": False,
        "description": "Tail the system syslog file (Linux only; needs root; ignores -I, always reads /var/log/syslog)",
        "examples": ["guider printsyslog -Q", "guider printsyslog -g \"*test*\" -J"],
    },

    # ------------------------------------------------------------------ #
    #  runCommand (generic pass-through — no dedicated specialized tool)  #
    # ------------------------------------------------------------------ #
    "cputest": {
        "requires_root": False,
        "output_type": "text",
        "streaming": True,
        "default_duration": "3s",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Generate CPU load for stress-testing (sort/matrix/fpu/memcpy workloads)",
        "main_arg_name": "load_ntask",
        "main_arg_desc": "positional LOAD[:NRTASK] (e.g. '250' or '250:4'); leave empty for default",
        "examples": ["guider cputest 250 -R 3", "guider cputest -q WORKLOAD:matrix -R 3"],
    },
    "memtest": {
        "requires_root": False,
        "output_type": "text",
        "streaming": True,
        "default_duration": "3s",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Allocate physical memory for stress-testing",
        "main_arg_name": "size_interval_count",
        "main_arg_desc": "positional SIZE[:INTERVAL:COUNT] (e.g. '1G' or '512M:1:0'); leave empty for default (100M)",
        "examples": ["guider memtest 1G -R 3", "guider memtest 512M -q PATTERN:seq -R 3"],
    },
    "iotest": {
        "requires_root": False,
        "output_type": "text",
        "streaming": True,
        "default_duration": "3s",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Run storage I/O operations and report elapsed time, MB/s, IOPS",
        "main_arg_name": "op_path",
        "main_arg_desc": "positional OP:PATH (e.g. 'read:/tmp/testfile'); leave empty for default read/write on cwd",
        "examples": ["guider iotest -i 3", "guider iotest read:TEST -R 5"],
    },
    "nettest": {
        "requires_root": False,
        "output_type": "text",
        "streaming": True,
        "default_duration": "3s",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Send UDP/TCP packets for network throughput/RTT testing",
        "main_arg_name": "protocol_ip_port",
        "main_arg_desc": "positional PROTOCOL:IP:PORT (e.g. 'tcp:192.168.1.1:9999'); leave empty for local loopback default",
        "examples": ["guider nettest -R 3", "guider nettest tcp:192.168.1.1:9999 -R 5"],
    },
    "list": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "List guider's own background/daemon processes (read-only)",
        "examples": ["guider list -J"],
    },

    # ------------------------------------------------------------------ #
    #  runCommand / androidPerf (util category — process/symbol/debug)    #
    # ------------------------------------------------------------------ #
    "addr2sym": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Resolve addresses/offsets to symbols from an ELF file or a running process",
        "main_arg_name": "target",
        "main_arg_desc": "FILE|PID|COMM to resolve against (also settable via -I); requires -g <OFFSET>",
        "examples": ["guider addr2sym -I /usr/bin/yes -g 0xab1cf", "guider addr2sym -I \"/usr/lib/*\" -g 0xab1cf"],
    },
    "sym2addr": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Resolve symbol names to addresses/offsets from an ELF file or a running process",
        "main_arg_name": "target",
        "main_arg_desc": "FILE|PID|COMM to resolve against (also settable via -I); requires -g <SYMBOL> (leave -g empty to list all)",
        "examples": ["guider sym2addr -I /usr/bin/yes -g testFunc", "guider sym2addr -I /bin/ls -g main"],
    },
    "demangle": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Demangle C++/Rust mangled symbol names",
        "main_arg_name": "symbols",
        "main_arg_desc": "mangled symbol, or '|'-separated list (e.g. '_ZN3art6Thread14CreateCallbackEPv')",
        "examples": ["guider demangle _ZN3art6Thread14CreateCallbackEPv -J"],
    },
    "retrace": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "De-obfuscate Android crash logs/stacks using an R8/ProGuard mapping.txt (-J is accepted but has no effect; output is always plain text)",
        "main_arg_name": "mapping_and_stack",
        "main_arg_desc": "comma-separated pair 'mapping.txt, stack.log' (exactly 2 existing file paths)",
        "examples": ["guider retrace \"mapping.txt, stack.log\""],
    },
    "printbind": {
        "requires_root": True,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Print dynamic-linker function binding status for a process (ptrace-based; no JSON support)",
        "main_arg_name": "task",
        "main_arg_desc": "target COMM|TID via -g (e.g. 'a.out'); optionally -c <FUNC> to filter one function",
        "examples": ["guider printbind -g a.out", "guider printbind -g a.out -c write"],
    },
    "dumpstack": {
        "requires_root": True,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": "Dump process stacks (via Android debuggerd) into a flame-graph SVG; '-q TREE' prints a text call tree instead. Currently Android-only at runtime (Linux path is unimplemented and exits with an error)",
        "main_arg_name": "target",
        "main_arg_desc": "PID|COMM, or comma-separated list (e.g. 'a.out, java')",
        "examples": ["guider dumpstack \"a.out, java\"", "guider dumpstack a.out -q TREE"],
    },
    "ps": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Show the process/task list",
        "examples": ["guider ps -J", "guider ps -g a.out -J", "guider ps -S m -J"],
    },
    "pstree": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Show the process tree",
        "main_arg_name": "comm_filter",
        "main_arg_desc": "COMM keyword filter, comma-separated (e.g. 'a.out, yes'); leave empty to show the full tree",
        "examples": ["guider pstree -J", "guider pstree a.out -J"],
    },
    "getpid": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Look up PID(s)/TID(s) by comm keyword",
        "main_arg_name": "keyword",
        "main_arg_desc": "COMM/PID keyword, wildcard or comma-separated (e.g. 'a.out' or '*chrome, *test*')",
        "examples": ["guider getpid a.out -J", "guider getpid \"*chrome\" -e t -J"],
    },
    "printsig": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Show signal handler/pending/blocked status for a process",
        "main_arg_name": "target",
        "main_arg_desc": "PID|COMM, comma-separated (e.g. 'a.out, java')",
        "examples": ["guider printsig a.out -J", "guider printsig -g 1234 -J"],
    },
    "printns": {
        "requires_root": True,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Show Linux namespaces on the system (no JSON support)",
        "main_arg_name": "ns_filter",
        "main_arg_desc": "namespace type filter, e.g. 'cgroup, net'; leave empty for all",
        "examples": ["guider printns", "guider printns \"cgroup, net\""],
    },
    "printcg": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Show the system cgroup tree",
        "main_arg_name": "subsystem",
        "main_arg_desc": "cgroup subsystem name filter, e.g. 'cpu' or 'cpu memory blkio'; leave empty for all",
        "examples": ["guider printcg -J", "guider printcg cpu -J"],
    },
    "printvma": {
        "requires_root": True,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Show kernel vmalloc memory objects on the system (no JSON support)",
        "main_arg_name": "keyword",
        "main_arg_desc": "keyword filter on the object caller (e.g. 'fork'); leave empty for all",
        "examples": ["guider printvma", "guider printvma -g fork"],
    },
    "printslab": {
        "requires_root": True,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Show kernel slab cache info (no JSON support)",
        "main_arg_name": "cache_name",
        "main_arg_desc": "slab cache name filter (e.g. 'dentry'); leave empty for all",
        "examples": ["guider printslab dentry", "guider printslab -S size"],
    },
    "getafnt": {
        "requires_root": True,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Show CPU affinity mask of threads (no JSON support)",
        "main_arg_name": "target",
        "main_arg_desc": "TID|COMM, comma-separated (e.g. 'a.out, 1234')",
        "examples": ["guider getafnt -g a.out, 1234"],
    },

    # ------------------------------------------------------------------ #
    #  runCommand (util category — file/ELF/format tools)                 #
    # ------------------------------------------------------------------ #
    "readelf": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Show ELF header/section/symbol/DWARF info for a binary",
        "examples": ["guider readelf -I /usr/bin/yes", "guider readelf -I /usr/bin/yes -q DEBUGINFO"],
    },
    "elftree": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Show shared-library dependency tree of an ELF file",
        "main_arg_name": "file",
        "main_arg_desc": "target ELF file path",
        "examples": ["guider elftree test.bin -J", "guider elftree test.bin -H 2 -J"],
    },
    "readdex": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Show DEX file info (classes/methods/strings) from a DEX/APK/JAR",
        "examples": ["guider readdex -I classes.dex -J", "guider readdex -I base.apk -q CLASSFILTER:\"*IActivity*\" -J"],
    },
    "readapk": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Analyze an Android APK: manifest, DEX, signing, native libs, resources",
        "examples": ["guider readapk -I app.apk -J", "guider readapk -I app.apk -q ONLYHEADER -J"],
    },
    "strings": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Print sequences of printable characters in a file",
        "examples": ["guider strings -I a.out", "guider strings -I a.out -g PEACE"],
    },
    "comp": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Compress one or more files/dirs (gzip, zip, or base64)",
        "main_arg_name": "path",
        "main_arg_desc": "file/dir path(s) to compress, comma-separated",
        "examples": ["guider comp guider.out", "guider comp guider.out -o guider.out.gz"],
    },
    "decomp": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Decompress files (gzip, lzma, zip, tar, base64, apk, zlib)",
        "main_arg_name": "path",
        "main_arg_desc": "compressed file path to decompress",
        "examples": ["guider decomp guider.zip -o ./test"],
    },
    "split": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Split a file into chunks by size and/or count",
        "main_arg_name": "path",
        "main_arg_desc": "file path to split",
        "examples": ["guider split \"guider.tgz\" -q CHUNK:10m"],
    },
    "merge": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Merge multiple files into a single output file",
        "main_arg_name": "paths",
        "main_arg_desc": "comma-separated file paths to merge, in order",
        "examples": ["guider merge \"guider.tgz, guider2.tgz\" -o guiderMerged.mg"],
    },
    "mkcache": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Build ELF symbol caches for specific files or running processes",
        "main_arg_name": "target",
        "main_arg_desc": "file path(s) or PID|COMM, comma-separated",
        "examples": ["guider mkcache /usr/bin/yes", "guider mkcache \"a.out, yes\" -q SEQUENTIAL"],
    },
    "dirdiff": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Show differences between exactly two directories (or a saved printdir snapshot)",
        "main_arg_name": "dirs",
        "main_arg_desc": "comma-separated pair of directory paths, e.g. '/data, /tmp'",
        "examples": ["guider dirdiff \"/data, /tmp\" -J", "guider dirdiff \"/data, /tmp\" -a -q SORT:SIZE -J"],
    },
    "less": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Print a file's contents through a pager-like viewer",
        "examples": ["guider less -I a.out"],
    },
    "print": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Print target files, including content inside compressed archives",
        "examples": ["guider print -I a.out, a.tar, a.zip", "guider print -I \"a.out, test*.txt\" -q HEAD:100"],
    },
    "printdir": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Show a directory's structure/size, optionally with attributes and filters",
        "main_arg_name": "dir_path",
        "main_arg_desc": "target directory path",
        "examples": ["guider printdir / -J", "guider printdir / -a -J"],
    },
    "printext": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Show ext4 inode attributes from a specific device file",
        "main_arg_name": "device_path",
        "main_arg_desc": "block device path, e.g. '/dev/sda1'",
        "examples": ["guider printext /dev/sda1", "guider printext /dev/sda1 -g data"],
    },
    "fadvise": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Predeclare a file-access pattern via posix_fadvise (RANDOM/SEQUENTIAL/WILLNEED/DONTNEED/NOREUSE)",
        "main_arg_name": "path_advice",
        "main_arg_desc": "'FILEPATH:ADVICE' (e.g. '/home/iipeace/a.out:DONTNEED')",
        "examples": ["guider fadvise /home/iipeace/a.out:DONTNEED", "guider fadvise /home/iipeace/a.out:WILLNEED"],
    },
    "readahead": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Initiate file readahead into page cache from a readahead list file",
        "main_arg_name": "list_file",
        "main_arg_desc": "path to a readahead list file",
        "examples": ["guider readahead readahead.list"],
    },

    # ------------------------------------------------------------------ #
    #  runCommand / androidPerf (util category — system/Android reports)  #
    # ------------------------------------------------------------------ #
    "mnttree": {
        "requires_root": True,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Show a process's mount namespace as a tree (root is only skipped when targeting guider's own PID; any explicit target argument triggers the root check)",
        "main_arg_name": "target",
        "main_arg_desc": "PID|COMM to inspect; leave empty to show guider's own mount tree",
        "examples": ["guider mnttree -J", "guider mnttree 1 -J"],
    },
    "sync": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Commit filesystem caches to disk (sync(2), or fsync(2) per file if a target is given)",
        "main_arg_name": "paths",
        "main_arg_desc": "comma-separated file paths to fsync individually; leave empty for a full system sync",
        "examples": ["guider sync", "guider sync \"TEST,TEST2\""],
    },
    "flush": {
        "requires_root": True,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Drop page/slab caches (reversible, non-destructive) or evict a specific file/PID's cached pages",
        "main_arg_name": "level_or_path",
        "main_arg_desc": "'1'=page cache, '2'=slab cache, '3'=both (default), or a file path; use -I <PID|COMM> to flush a process's mapped/open files instead",
        "examples": ["guider flush", "guider flush 3", "guider flush -I \"*systemd*\""],
    },
    "printinfo": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Show a system general info summary",
        "examples": ["guider printinfo -J"],
    },
    "printkconf": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Print kernel build config (from /proc/config.gz or /boot/config-*; no JSON support)",
        "main_arg_name": "config_filter",
        "main_arg_desc": "wildcard filter on CONFIG_* names (e.g. 'CONFIG_BPF*'); leave empty for all",
        "examples": ["guider printkconf \"CONFIG_BPF*\"", "guider printkconf -I /boot/config-4.4.0-210-generic"],
    },
    "getprop": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": "Get an Android system property value",
        "main_arg_name": "prop_name",
        "main_arg_desc": "property name or wildcard (e.g. 'init.test.*')",
        "examples": ["guider getprop \"ro.build.*\""],
    },
    "watchprop": {
        "requires_root": False,
        "output_type": "text",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": (
            "Watch Android system properties for changes in real time. IMPORTANT: guider does NOT bound its own "
            "runtime by -R — confirmed by live testing to keep running past the given duration, so always call "
            "with an explicit outer duration/timeout on the caller side."
        ),
        "main_arg_name": "prop_spec",
        "main_arg_desc": "property name/wildcard, optionally '|value1++value2' to match only specific values (e.g. 'test|done++finish')",
        "examples": ["guider watchprop \"*test\" -R 10s"],
    },
    "bugrep": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": "Generate a full Android bugreport archive for debugging",
        "main_arg_name": "out_path",
        "main_arg_desc": "optional output directory/file path; leave empty for the default location",
        "examples": ["guider bugrep", "guider bugrep /data/local/tmp/test"],
    },
    "scrrec": {
        "requires_root": False,
        "output_type": "file",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": True,
        "description": "Record the Android display to an mp4 file",
        "examples": ["guider scrrec -o /data/output.mp4", "guider scrrec -q VIDEOTIMELIMIT:60"],
    },
    "printboot": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "androidPerf",
        "semaphore": False,
        "android_only": False,
        "description": "Print boot-time process/timing info (works cross-platform; Android boot props are optional and it falls back to generic process boot data on Linux)",
        "examples": ["guider printboot -J", "guider printboot -q SORT:cpu -J"],
    },

    "printevent": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Print a one-line-per-event table of critical events (Android ANR/crash/tombstone, kernel OOM-kill/Oops/panic/segfault, LMK, Linux .crash and coredump files); duplicates are merged; src is the source file path of the event; -I reads saved kernel logs (dmesg, dmesg -T, journalctl, syslog, raw /dev/kmsg, logcat; plain or gz/xz, at most 64MB each) and /dev/kmsg may need root when dmesg_restrict=1; -q SINCE:<duration> (30m, 1h, 2d) keeps only events newer than now minus the duration, it is not an epoch; -q UPTIME adds an UPTIME column to the table and uptime/bootEpoch (seconds since boot) to -J output, except for -I files (shown as - in the table)",
        "examples": ["guider printevent -J", "guider printevent -q SINCE:1h -g system_server -J", "guider printevent -I dmesg.txt -J", "guider printevent -J -q UPTIME", "guider printevent -q UPTIME"],
    },

    # ------------------------------------------------------------------ #
    #  runCommand (util category — network/IPC/systemd/misc-report)       #
    # ------------------------------------------------------------------ #
    "ping": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Send ICMP ECHO_REQUEST to network hosts. IMPORTANT: without -R, this repeats INFINITELY (count=sys.maxsize) — always pass an explicit duration/-R",
        "main_arg_name": "targets",
        "main_arg_desc": "IP/hostname, comma-list, or wildcard range (e.g. '192.168.1.*' or '192.168.1.10-250')",
        "examples": ["guider ping www.google.com -R 3 -J", "guider ping \"192.168.1.*\" -R 5s -J"],
    },
    "req": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Send an HTTP request and print the result (no JSON support)",
        "main_arg_name": "request_spec",
        "main_arg_desc": "'METHOD#http://host:port' or plain 'http://host:port' (e.g. 'GET#http://127.0.0.1:5000')",
        "examples": ["guider req http://127.0.0.1:5000", "guider req POST#DATA:\"data\"#http://127.0.0.1:5000"],
    },
    "watch": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": (
            "Watch files/directories for inotify events in real time (-J genuinely emits one JSON object per "
            "event). IMPORTANT: guider does NOT bound its own runtime by -R — the loop runs forever until the "
            "process is killed, so always call with an explicit outer duration. Also attempts to raise "
            "/proc/sys/fs/inotify/max_user_instances to 8192 on start; root is NOT required for this to work — "
            "confirmed via source (SysMgr.writeFile() swallows the PermissionError internally and returns False "
            "instead of raising) and live testing: without root it just keeps the existing (lower) instance "
            "limit and continues watching normally, it does not hard-fail"
        ),
        "main_arg_name": "path_spec",
        "main_arg_desc": "path/glob to watch, optionally 'PATH:EVENT:FILE:CMD' (e.g. '*.txt')",
        "examples": ["guider watch /tmp -R 10s -J"],
    },
    "fetop": {
        "requires_root": False,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": (
            "Monitor files/directories for inotify events in real time — the 'top' (aggregated-table) display "
            "variant of the same watcher used by 'watch' (both dispatch to SysMgr.doWatch(); -J genuinely emits "
            "one JSON object per event). IMPORTANT: guider does NOT bound its own runtime by -R — the loop runs "
            "forever until the process is killed, so always call with an explicit outer duration. Also attempts "
            "to raise /proc/sys/fs/inotify/max_user_instances to 8192 on start; root is NOT required for this to "
            "work — confirmed via source (SysMgr.writeFile() swallows the PermissionError internally and returns "
            "False instead of raising) and live testing: without root it just keeps the existing (lower) instance "
            "limit and continues watching normally, it does not hard-fail"
        ),
        "main_arg_name": "path_spec",
        "main_arg_desc": "path/glob to watch, optionally 'PATH:EVENT:FILE:CMD' (e.g. '*.txt')",
        "examples": ["guider fetop /tmp -R 10s -J"],
    },
    "systop": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "10s",
        "min_kernel": "",
        "mcp_tool": "ftraceProfile",
        "semaphore": False,
        "android_only": False,
        "description": (
            "Per-syscall latency/count top for a specific thread via ptrace (Debugger mode=\"syscall\", NOT "
            "ftrace despite the ftraceProfile grouping — grouped here for consistency with sibling ptrace-based "
            "commands btop/kstop). Root is required only when attaching to an already-running -g <TID|COMM>; "
            "launching its own child command (e.g. 'guider systop ls') does not require root"
        ),
        "examples": ["guider systop -g <pid>", "guider systop ls -R 2"],
    },
    "systat": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Print a system status snapshot",
        "examples": ["guider systat -J"],
    },
    "topdiff": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Diff two or more saved 'top' report files",
        "main_arg_name": "files",
        "main_arg_desc": "comma-separated file paths or glob (e.g. 'tc1.out, tc2.out' or 'tc*.out')",
        "examples": ["guider topdiff \"tc1.out, tc2.out\" -J"],
    },
    "topsum": {
        "requires_root": False,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Summarize one or more saved 'top' report files",
        "main_arg_name": "files",
        "main_arg_desc": "file path(s) or glob (e.g. 'output*.out')",
        "examples": ["guider topsum output.out -J"],
    },
    "printenv": {
        "requires_root": True,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Print environment variables of a process (root is only skipped when no target argument is given at all, which never applies when called via MCP)",
        "main_arg_name": "target",
        "main_arg_desc": "PID or COMM name",
        "examples": ["guider printenv a.out -J", "guider printenv -g 1234 -J"],
    },
    "printconn": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Show a real-time IPC connection graph (pipe/socket) of processes via /proc/fd. -J is accepted in help but has no effect — printDepTree always prints a text tree",
        "main_arg_name": "focus_pid",
        "main_arg_desc": "optional PID to center the graph on; leave empty for the whole system",
        "examples": ["guider printconn", "guider printconn 1234"],
    },
    "printdbus": {
        "requires_root": True,
        "output_type": "json",
        "streaming": True,
        "default_duration": "5s",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Snoop D-Bus messages in real time",
        "examples": ["guider printdbus -R 5s -J"],
    },
    "printdbusintro": {
        "requires_root": True,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Print D-Bus introspection data",
        "examples": ["guider printdbusintro -J"],
    },
    "printdbusstat": {
        "requires_root": True,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Print D-Bus statistics",
        "examples": ["guider printdbusstat -J"],
    },
    "printdbussub": {
        "requires_root": True,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Print D-Bus signal subscription info",
        "examples": ["guider printdbussub -J"],
    },
    "printsdfile": {
        "requires_root": False,
        "output_type": "text",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Print systemd unit file contents (Linux/systemd only; no JSON support despite similar sibling commands)",
        "main_arg_name": "unit_filter",
        "main_arg_desc": "unit name filter (e.g. 'test'); leave empty for all",
        "examples": ["guider printsdfile", "guider printsdfile -g test"],
    },
    "printsdinfo": {
        "requires_root": True,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Print systemd info (via D-Bus; Linux/systemd only)",
        "examples": ["guider printsdinfo -J"],
    },
    "printsdunit": {
        "requires_root": True,
        "output_type": "json",
        "streaming": False,
        "default_duration": "",
        "min_kernel": "",
        "mcp_tool": "runCommand",
        "semaphore": False,
        "android_only": False,
        "description": "Print systemd unit status list (via D-Bus; Linux/systemd only)",
        "examples": ["guider printsdunit -J"],
    },
}

# ---------------------------------------------------------------------------
# Commands that are BLOCKED from MCP exposure
# ---------------------------------------------------------------------------
BLOCKED_COMMANDS: set = {
    # System control / destructive
    "kill", "tkill", "freeze", "pause", "hook", "cgroup",
    "swapout", "limitcpu", "limitcpuset", "limitcpuw", "limitmem",
    "limitmemsoft", "limitpid", "limitread", "limitwrite",
    "setafnt", "setcpu", "setsched", "setprop", "sysrq", "exec",
    # prlimit()-based DoS primitive: mutation form ("-g TID:RTYPE:SLIM:HLIM")
    # sets arbitrary RLIMIT_* (e.g. RLIMIT_CPU) on any target PID
    "rlimit",
    # ptrace-based code injection/execution inside an arbitrary target thread
    # (-c SYM|ADDR:CMD) — a strictly stronger primitive than kill. NOT the same
    # concern as the "remote command whitelist" mentioned below under
    # server/cli (that's guider's own IPC command bus); this is local ptrace.
    "remote",
    # LLM loop prevention. Note: "askai"/"askrun"/"aiperiodic" are not actual
    # guider.py top-level commands (they're -q option keys, see BLOCKED_OPTS
    # below) — listed here defensively/redundantly so a future cleanup of
    # this set doesn't mistake BLOCKED_OPTS as the only enforcement point.
    "ask", "chat", "embed", "rag",
    "askai", "askrun", "aiperiodic",
    # Smoke-test meta-command: launches every registered command in turn,
    # including the destructive ones above, without confirmation
    "cmdtest",
    # Guider's own client/server IPC protocol — unauthenticated by default
    # (AUTHCOMM/AUTHCMDLINE/AUTHUSER/AUTHGROUP/AUTHGROUPS are opt-in), and the
    # remote command whitelist lets a client os.kill() arbitrary PIDs with no
    # ALLOWRUN-style gate (unlike "run", which does require ALLOWRUN)
    "server", "cli",
    # HTTP/TCP file server: binds 0.0.0.0 by default with no auth, serves the
    # entire target directory tree to any network peer
    "fserver",
    # Custom HTTP server whose "graph" endpoint makes guider originate a
    # connection to an attacker-supplied ip/port query param (SSRF pivot)
    "hserver",
    # Sends raw UDP/TCP packets to a caller-specified IP:PORT — network probe/
    # flood primitive with no legitimate MCP use case
    "send",
    # Event/remote-control bus: CMD_ASKRUN/CMD_AUTOSIGNAL/CMD_AUTOSWAPOUT etc.
    # can kill, OOM-adjust, or resource-limit an arbitrary target process
    "event",
    # start/stop send SIGINT via sendSignalProcs(), which — when given an
    # explicit PID argument — signals that PID unconditionally without
    # verifying it belongs to a guider process
    "start", "stop",
    # Raw mount(2)/umount2(2) syscall wrappers (SysMgr.mount/SysMgr.umount) —
    # arbitrary device/target/flags including REMOUNT/RDONLY/force-unmount,
    # with no checkRootPerm() gate in the Python wrapper itself (only the
    # kernel's CAP_SYS_ADMIN check protects it). Filesystem-mutating and
    # unbounded; no legitimate MCP use case.
    "mount", "umount",
    # Not yet classified for MCP exposure. helptest prints every command's
    # help in sequence (same meta-command family as cmdtest); bgtop shares
    # the input_file process-spawn path (see guider_adapter.py), so it stays
    # blocked until catalog exposure is decided explicitly.
    "bgtop", "helptest",
}

# ---------------------------------------------------------------------------
# Extra -q options that are BLOCKED for security
# ---------------------------------------------------------------------------
BLOCKED_OPTS: set = {
    # LLM loop
    "ASKAI", "ASKRUN", "AIPERIODIC", "LLMPROVIDER", "LLMMODEL",
    # LLMPERIOD is a plain alias for AIPERIODIC (LLMMgr._initPeriodicAI()
    # reads "AIPERIODIC or LLMPERIOD") - without this, "-q LLMPERIOD:5" on
    # ANY allowed command (e.g. plain "top") arms the periodic-AI trigger
    # loop with no other precondition, fully bypassing the AIPERIODIC block
    "LLMPERIOD",
    # Global switch gating RUN/KILL/TERM/AUTOSIGNAL event-command execution
    # (checked via bare "ALLOWRUN" in SysMgr.environList) - appending this
    # to any allowed command's extra_opts silently upgrades any pre-existing
    # admin-configured threshold/EVENTCMD/ASKRUN automation from advisory-
    # only into live arbitrary process kill/exec for the rest of the process
    "ALLOWRUN",
    # Feeds _validateLLMCommand()'s extraAllow whitelist - an unconditional
    # bypass of the normal LLM-command allowlist, independent of ALLOWRUN
    "LLMALLOWCMD",
    # Same exfiltration/SSRF rationale that already justifies blocking
    # LLMPROVIDER/LLMMODEL above - redirects the outbound LLM endpoint and
    # injects an attacker-chosen credential into any triggered LLM call
    "LLMCUSTOM_API_KEY", "LLMCUSTOM_BASE_URL",
    # Arbitrary-path JSONL append-write primitive: _llmAuditLog() does
    # SysMgr.writeFile(logPath, ..., append=True) with zero path validation,
    # and this key name contains none of FILE/PATH/DIR so it also bypasses
    # _filter_opts()'s separate path-traversal check for other path options
    "LLMAUDITLOG",
    # NOTE: LLMBUDGET (the ASKAI/ASKRUN cost-cap circuit breaker) is
    # intentionally NOT listed here. TaskAnalyzer._checkLlmBudgetGate()
    # only ever coerces it through float() to compare against a running
    # cost counter - same "numeric-only, not an injection vector" precedent
    # as TCPDUMPFILESIZEMB/TCPDUMPFILECNT below - and it's restrictive-only
    # (can only make a call refuse to dispatch, never widen what an already-
    # allowed command can do), so blocking it would only remove a safety
    # control without closing any vector

    # Command execution
    "EXITCMD", "PRINTCMD",
    # File manipulation
    "DUPOUTPATH", "OUTFILEUSER", "OUTFILEPERM",
    # Arbitrary process/command execution (createCmdProcess/createProcess or a
    # nested guider.py re-exec that fully bypasses this filter)
    "RUNCMDLIST", "EVENTCMD", "GUIDERCMD", "WATCHLOGCMD",
    # _runCmdList() (bugrep/bugrec) Popen()s these with no validation; argv[0] is caller-controlled.
    "STARTCMDLIST", "STARTCMD", "ENDCMDLIST", "ENDCMD",
    # Appended to a fixed `dumpsys` argv and executed. Also settable via andcmd's -q options, which
    # _ANDCMD_ALLOWED_SUBCOMMANDS (main_arg only) does not cover.
    "VHALCMD", "CSCMD",
    # bugrec runs this verbatim as argv (argv[0] caller-controlled). TCPDUMPFILESIZEMB/TCPDUMPFILECNT are
    # coerced to numbers and intentionally not listed.
    "TCPDUMP",
    # bugrec launches sperf/hprof from these in-process, bypassing the device_id requirement the adapter
    # enforces for those commands.
    "CPUPROF", "MEMPROF",
    # Tool-path options meant for a human operator in guider.conf. Each becomes argv[0] (or a dlopen target
    # for LIBDLT/LIBLLVM, whose constructors run on load) with no check or only os.path.isfile().
    "PERFETTO", "SIMPLEPERF", "TRACECONV", "SCREENCAP", "OATDUMP",
    "ADDR2LINE", "OBJDUMP", "LIBDLT", "LIBLLVM",
    # Same as above; reachable via perfetto -I <file> analysis, which needs no device_id.
    "TRACEPROCESSOR",
    # Same as above: argv[0] with an existence-only check (CMD has none).
    "CMD", "PERFBIN", "LLVMSYMBOLIZER",
    # Bare -q DESC makes doBugRecord() block in sys.stdin.read() waiting for a description; the adapter's
    # subprocess inherits the MCP/REST server's own stdin, so it would consume the server's request stream.
    "DESC",
    # guider re-parses the nested option string when the timer fires without going back through
    # _filter_opts(), so these smuggle any blocked option past this whole set.
    "DYNRUNTIMEOPT", "DYNUPTIMEOPT",
    # Same sink as the blocked `swapout` command, read by the shared monitoring loop.
    "SWAPOUT",
    # Redirect a spawned child's stdio to a caller-chosen path with no validation. The names contain none of
    # FILE/PATH/DIR, so the generic path check misses them.
    "STDIN", "STDOUT", "STDERR",
    # Values are %-formatted unescaped into am/settings argv; a space injects extra flags.
    "SETDEBUG", "CLEARDEBUG", "SETSETTINGS",
    # Reach the same doLimit() sinks as the blocked limit* commands via applyEnvironVars(), which runs for any
    # command carrying -q.
    "LIMITCPU", "LIMITCPUW", "LIMITCPUSET", "LIMITMEM", "LIMITMEMSOFT",
    "LIMITREAD", "LIMITWRITE", "LIMITPID",
    # Same as above for the blocked `cgroup` command (applyCgroupVars -> doCgroup).
    "APPLYCG",
    # Reach the same setProp() sink as the blocked `setprop` command (fixed ro.debuggable/ro.profileable=true).
    "SETDEBUGGABLE", "SETPROFILEABLE",
    # parseEnvironVars() installs these into os.environ and every spawned child's env (LD_PRELOAD,
    # LD_LIBRARY_PATH, PATH hijack), undermining the 'fixed argv[0] is safe' assumption.
    "ENV", "ENVFILE", "ENVPROC", "CLEARENV",
    # Echo an arbitrary file or directory listing into nearly any streaming command's response; the generic
    # sensitive-path denylist is too narrow for that reach.
    "DUMPFILE", "DUMPFILEB64",
    # Registers a signal handler whose value is fed straight into
    # handleEventCmd() — the same generic event-command dispatcher every
    # option above ultimately reaches. This makes REGSIGCMD a meta-gateway:
    # blocking individual option names does not stop a value like
    # "SIGUSR1:RUNCMDLIST:evil" from smuggling in any other event-command,
    # blocked or not. Inspecting/parsing the value itself is out of scope
    # here (false-positive risk, needs its own design) — tracked as a known
    # residual gap, not something this set can close on its own.
    "REGSIGCMD",
    # RUNPKGLIST's 4th field is a raw `am start` argv suffix, CONTENT can append flags (e.g. --bind) to
    # `content update`, and all three reach doPerfetto()'s COMMAND section via -q, bypassing the main_arg-only
    # andcmd allowlist.
    "RUNPKGLIST", "CONTENT", "INPUT",
    # Documented raw argv add/remove flags for simpleperf/screenrecord/screencap; scrcap/scrrec run locally
    # without device_id.
    "ADDRECOPT", "RMRECOPT", "ADDCAPOPT", "RMCAPOPT",
    # applySettingVars() writes the caller's value verbatim through the SETSETTINGS sink
    # (e.g. PACKAGEVERIFIER:0, AIRPLANEMODE:1).
    "SHOWTOUCH", "POINTERLOCATION", "DEBUGVIEWATTRIBUTES",
    "WINDOWANIMATION", "TRANSITIONANIMATION", "ANIMATOR",
    "AIRPLANEMODE", "MOBILEDATA", "PERMISSIONCONTROL",
    "INSTALLNONMARKETAPP", "PACKAGEVERIFIER", "VERIFYADBINSTALL",
    "SCREENOFFTIMEOUT", "SCREENBRIGHTNESS", "SCREENBRIGHTNESSMODE",
    "SCREENSTAYONPLUG", "SCREENROTATION", "SCREENUSERROTATION",
    "GPUPROFILING", "STRICTMODE",
    # applyPriority() appends a trusted pid to the caller's value; a 3-field value shifts the target to a
    # caller-chosen pid with no event-command gate. EXECSCHED shares the flaw (reachable via logcat and
    # createProcess()).
    "REPSCHED", "CHILDSCHED", "TRACEESCHED", "EXECSCHED",
    # Reach mount()/umount() like the blocked commands; UMOUNTCG with no target list unmounts every cgroup
    # controller on the host.
    "MOUNTCG", "UMOUNTCG",
    # doPerfetto() applies these to every package matching a wildcard value ('*'): clear data, uninstall,
    # force-stop, enable/disable across all users.
    "CLEARPKGLIST", "UNINSTALLPKG", "STOPPKGLIST", "ENABLEPKGLIST",
    "DISABLEPKGLIST",
    # Same COMMAND-section bypass of the andcmd allowlist: arbitrary broadcast, APK install, permission
    # grant/revoke, service start/stop.
    "BROADCAST", "INSTALLPKG", "GRANTPERM", "REVOKEPERM", "STARTSERVICE",
    "STOPSERVICE",
    # Reads each given path with no validation and can echo it back via SERVERTASK. The name evades the
    # path heuristic.
    "ADDCONFIG",
    # Raw argv add/remove flags for the report phase: traceconv (perfetto) and `simpleperf report-sample`
    # (sperf, bugrec CPUPROF).
    "ADDREPOPT", "RMREPOPT",
    # Extra comma items become arbitrary simpleperf argv flags, like ADDRECOPT.
    "ADDTPFILTER",
    # Unvalidated path prefix for ~20 bugrep/bugrec output artifacts; TITLE:../../x redirects all of them
    # outside the validated report folder. The name evades the path heuristic.
    "TITLE",
    # Copies a file or whole directory tree into the returned zip; _is_accessible_path() allows any existing
    # path, too weak here (same as DUMPFILE).
    "INCFILE",
    # Same bypass; single-target state changes: pm clear, force-stop, wifi/bluetooth toggle, dumpheap to a
    # caller-chosen path, vehicle key injection, rotation.
    "CLEARDATA", "FORCECLOSE", "TOGGLEWIFI", "TOGGLEBT", "DUMPHEAP",
    "CARKEY", "SETORIENTATION", "TASKCTL",
    # Read-only, but outside andcmd's 6-entry diagnostic allowlist; blocking keeps that allowlist's intent true.
    "GETGFXINFO", "GETWINDOWINFO", "GETACTLIST", "GETACTSTAT",
    "GETPERMLIST", "GETDUMPLIST",
    # Prints os.environ to stderr, which the adapter returns in `warnings`, leaking the MCP server's
    # environment (tokens/API keys).
    "PRINTENV",
    # Delete files in a caller-chosen directory until a size/count threshold is met; _is_accessible_path()
    # accepts any /tmp/ path. The REPDIR variants are only incidentally unexploitable today.
    "LIMITDIR", "LIMITDIRCNT", "LIMITDIRINIT", "LIMITDIREXIT",
    "KEEPREPDIRFILECNT", "LIMITREPDIR", "REMOVEREPDIR", "REMOVEEXREPDIR",
    "REMOVENOREP",
    # Truncates and overwrites any existing writable file with guider's PID.
    "MKPIDFILE",
    # Copy/move guider's report output to a caller-chosen existing directory (copy is chmod 0o777). Same weak
    # destination check as the blocked DUPOUTPATH, and it applies to nearly any command writing via -o.
    "MVREPDIR", "CPREPDIR",
    # Embedded unescaped into the perfetto protobuf-text config, so a quote/newline injects extra
    # data_sources/trigger_config blocks. CPUFREQ/THERMAL/ARTMETHOD also gate their data source, so they are
    # blocked outright rather than sanitized.
    "BLOCKTO", "CPUFREQ", "CPUFREQPOLL", "THERMAL", "THERMALPOLL",
    "ARTMETHOD", "ARTLEVEL", "OOMTIMEOUT", "TRIGGER", "TRIGGERMODE",
    "TRIGGERTIMEOUT", "SYSPROP", "FTRACE", "ANDLOGTAG", "ANDLOGID",
    # Open any path as an ELF (existence oracle plus partial content disclosure); the names evade the path
    # heuristic.
    "PRELOAD", "PRELOADLIST",
    # Parsed with open() and no size/type limit (/dev/zero grows memory unbounded); _is_accessible_path()
    # allows any existing path.
    "DBCFILE",
    # Concatenated as /dev/%s before stat(); '../..' escapes /dev (existence oracle). It spells FILT, not
    # FILE, so the path heuristic skips it.
    "DEVFILTER",
    # Without -I, printand falls through to a live logcat branch; RAWFILE becomes logcat's -f target or a
    # redirectFd() stdout (same sink as STDOUT).
    "RAWFILE",
    # dlopen()ed unvalidated like LIBDLT/LIBLLVM. Not reachable from the adapter today; blocked because it
    # is free to close.
    "LIBPYTHON",
    # Top-family modes call setServerNetwork() on every run; UDSSOCK is honored and an existing file at that
    # path is os.remove()d before bind, then chmodded. Blocking UDSSOCK alone is enough (SETUDSMASK/NOUDSMASK
    # are inert without it).
    "UDSSOCK",
    # Reads an arbitrary file/directory into the report every interval of any top-family command
    # (RECFILESIZE is numeric-coerced, not listed).
    "RECFILE",
    # Opened and parsed line by line with no size/type limit; line content surfaces in translated output.
    "MAPFILE",
    # Redirect which file is opened and merged as the debug-symbol ELF (arbitrary file parsed as ELF, like
    # PRELOAD); _is_accessible_path() is not enough for the DIR/PATH ones.
    "REPELF", "DEBUGDIRPATH", "BUILDIDDIR",
    # Start the NetworkMgr listener (same loop as the blocked server/cli/hserver/fserver) from inside any
    # command via runTaskTop() -> execReceiverTask(). AUTHCOMM:* authorizes every client, and client command
    # lines go through reqHandler()/parseAnalOption(), which never consult BLOCKED_OPTS/BLOCKED_COMMANDS.
    # AUTH* options stay unblocked: they are inert without a listener.
    "UDSSERVER", "TCPSERVER",
    # UtilMgr.callPyFunc() exec()s the file at the given path as Python source in-process before looking up
    # the function; these three options reach it from the top-family loop.
    "REPORTFUNC", "STARTCONDFUNC", "EXITCONDFUNC",
    # Every remaining ANDCMDLIST key is also read from SysMgr.environList by doPerfetto()'s COMMAND dispatch,
    # so -q smuggles it past the main_arg-only allowlist (WAKESCREEN/SLEEPSCREEN change power state, GET*
    # exfiltrate diagnostics, MEMTOP/OVERLAY arm heap profiling).
    "GETALARMLIST", "GETANRINFO", "GETBATTERYINFO", "GETBROADCASTLIST", "GETCPUINFO",
    "GETDISPLAYINFO", "GETDOZEINFO", "GETFEATURELIST", "GETJOBLIST",
    "GETLIBRARYLIST", "GETPKGLISTINFO", "GETPOWERINFO", "GETPROCSTATS",
    "GETWAKELOCK", "GETSETTINGS", "GETUSERLIST", "GETWINDOWSTAT",
    "GETTASKSTAT", "GETSERVICESTAT", "GETSURFACESTAT", "MEMTOP", "OVERLAY",
    "RESETGFXSTATS", "SCREENINFO", "SLEEPSCREEN", "WAKESCREEN",
    # SysMgr.updateThreshold() loads the config file at the given path (_is_accessible_path() is not
    # enough, the name has no FILE/PATH/DIR) and merges its <threshold> section into thrData, so a
    # crafted file injects arbitrary threshold rules/actions into any top-family command.
    "UPDATETHRESHOLD",
    # drawFlame() pickle.loads()s the .sample file given here, ungated (deserialization RCE). The name
    # evades the path heuristic.
    "LOADSAMPLE",
    # pcaptop's pcap writer: PCAPSAVE is an arbitrary-path file-creation primitive (the name has no FILE/PATH/DIR
    # substring, so _filter_opts()'s path check never sees it) and a bare PCAPSAVE writes ./pcaptop.pcap. Writing
    # captured traffic to disk is not an MCP use case. PCAPMAXMB only sizes that file and makes pcaptop fail
    # without PCAPSAVE ("needs -q PCAPSAVE"), so it is stripped too, to leave a clear "blocked option" warning
    # instead of a run that errors out.
    "PCAPSAVE", "PCAPMAXMB",
    # Child-guider monitor switches: GUIDERMON/TASKMON fork a nested
    # guider top, GUIDERMONOPT/TASKMONOPT split on "|" into raw argv
    # tokens for that child (any flag, e.g. -o<path> or -c<cmd>), and
    # TASKMONOUT becomes the child's -o output path with no validation.
    # None of that re-enters _filter_opts(), so the whole family is
    # blocked. SYSMON (mkcache) and BDMON (bugrec) arm the same nested
    # monitors and are blocked with them.
    "GUIDERMON", "GUIDERMONOPT", "TASKMON", "TASKMONOPT", "TASKMONOUT",
    "SYSMON", "BDMON",
}


# Pre-built index: mcp_tool → list of command names (built once at import time)
_TOOL_COMMANDS: dict = {}
for _cmd, _meta in CATALOG.items():
    _TOOL_COMMANDS.setdefault(_meta["mcp_tool"], []).append(_cmd)

# Canonical list of MCP tool names exposed by mcp/guider-mcp.py. Every command
# in CATALOG maps to one of these via mcp_tool (see _TOOL_COMMANDS above);
# "guiderHelp" is the one tool with no CATALOG-driven command enum of its own,
# so it's appended explicitly. Kept here as the single source of truth so
# guider-mcp.py's _ALLOWED dict and the openapi JSON's guiderHelp.tool_name
# enum can both be validated/generated against it instead of hand-duplicating
# the same 10 names.
MCP_TOOL_NAMES = tuple(sorted(_TOOL_COMMANDS)) + ("guiderHelp",)


def get_tool_commands(mcp_tool: str) -> list:
    """Return all command names assigned to the given MCP tool (O(1) lookup)."""
    return _TOOL_COMMANDS.get(mcp_tool, [])


def get_all_tool_commands() -> dict:
    """Return a shallow copy of the full mcp_tool -> [commands] index."""
    return dict(_TOOL_COMMANDS)


def get_catalog_entry(command: str) -> dict | None:
    """Return metadata for a command, or None if unknown/blocked."""
    if command in BLOCKED_COMMANDS:
        return None
    return CATALOG.get(command)


def validate_catalog() -> list[str]:
    """
    Validate CATALOG entries for common integrity issues.

    Checks:
    - android_only=True commands placed in a tool without device_id support
    - streaming=True commands missing default_duration
    - semaphore=True commands missing requires_root

    Returns a list of issue strings (empty = all clear).
    """
    _TOOLS_WITH_DEVICE_ID = frozenset({"androidPerf", "bpfTrace", "runCommand"})
    issues: list[str] = []

    for cmd, meta in CATALOG.items():
        tool = meta.get("mcp_tool", "")

        # android_only commands must be in a tool that accepts device_id
        if meta.get("android_only") and tool not in _TOOLS_WITH_DEVICE_ID:
            issues.append(
                f"[android_only] '{cmd}' is android_only=True but mcp_tool='{tool}' "
                f"has no device_id parameter (expected one of {sorted(_TOOLS_WITH_DEVICE_ID)})"
            )

        # streaming commands should declare a default_duration
        if meta.get("streaming") and not meta.get("default_duration"):
            issues.append(
                f"[streaming] '{cmd}' has streaming=True but default_duration is empty"
            )

        # semaphore (tracefs) commands need root
        if meta.get("semaphore") and not meta.get("requires_root"):
            issues.append(
                f"[semaphore] '{cmd}' has semaphore=True but requires_root=False"
            )

    _overlap = set(CATALOG) & BLOCKED_COMMANDS
    if _overlap:
        issues.append(f"[blocked_overlap] commands in both CATALOG and BLOCKED_COMMANDS: {sorted(_overlap)}")

    return issues


def validate_openai_function_defs() -> list[str]:
    """
    Validate that openapi/function_definitions_openai.json's per-tool command
    enum arrays match get_tool_commands() for the same tool (i.e. that the
    hand-maintained OpenAI function-calling schema hasn't drifted from CATALOG).

    The JSON file is located relative to this file's own location
    (os.path.dirname(__file__)/../openapi/function_definitions_openai.json) so
    this works regardless of checkout location. If the file can't be found or
    parsed, validation is skipped with a note instead of raising.

    Returns a list of issue strings (empty = all clear).
    """
    import json as _json

    issues: list[str] = []

    _here = os.path.dirname(os.path.abspath(__file__))
    _json_path = os.path.normpath(
        os.path.join(_here, "..", "openapi", "function_definitions_openai.json")
    )

    if not os.path.isfile(_json_path):
        return [
            f"[openai_defs] SKIPPED: {_json_path} not found "
            f"(cannot validate against CATALOG)"
        ]

    try:
        with open(_json_path, "r") as _f:
            _defs = _json.load(_f)
    except (OSError, ValueError) as e:
        return [f"[openai_defs] SKIPPED: failed to load {_json_path}: {e}"]

    _tools_to_check = (
        "systemMonitor", "bpfTrace", "ftraceProfile", "networkTrace",
        "androidPerf", "memoryAnalyze", "visualize", "logAnalyze",
    )

    _by_name = {}
    for _entry in _defs if isinstance(_defs, list) else []:
        _fn = _entry.get("function", {}) if isinstance(_entry, dict) else {}
        _name = _fn.get("name")
        if _name:
            _by_name[_name] = _fn

    for _tool in _tools_to_check:
        _fn = _by_name.get(_tool)
        if _fn is None:
            issues.append(f"[openai_defs] '{_tool}' has no matching function definition in {_json_path}")
            continue

        _cmd_prop = _fn.get("parameters", {}).get("properties", {}).get("command", {})
        _enum = _cmd_prop.get("enum")
        if _enum is None:
            issues.append(f"[openai_defs] '{_tool}' function definition has no 'command.enum' field")
            continue

        _expected = set(get_tool_commands(_tool))
        _actual = set(_enum)

        _missing = _expected - _actual
        _extra = _actual - _expected
        if _missing:
            issues.append(
                f"[openai_defs] '{_tool}' enum is missing commands present in CATALOG: {sorted(_missing)}"
            )
        if _extra:
            issues.append(
                f"[openai_defs] '{_tool}' enum has stale/extra commands not in CATALOG: {sorted(_extra)}"
            )

    # guiderHelp's tool_name.enum should list exactly the 10 MCP tool names
    # (the other 8 command enums above are per-tool CATALOG command lists;
    # this one is the list of tool names itself, so it's checked against
    # MCP_TOOL_NAMES instead of get_tool_commands()).
    _help_fn = _by_name.get("guiderHelp")
    if _help_fn is None:
        issues.append(f"[openai_defs] 'guiderHelp' has no matching function definition in {_json_path}")
    else:
        _tool_name_prop = _help_fn.get("parameters", {}).get("properties", {}).get("tool_name", {})
        _tool_name_enum = _tool_name_prop.get("enum")
        if _tool_name_enum is None:
            issues.append(f"[openai_defs] 'guiderHelp' function definition has no 'tool_name.enum' field")
        else:
            _expected = set(MCP_TOOL_NAMES)
            _actual = set(_tool_name_enum)

            _missing = _expected - _actual
            _extra = _actual - _expected
            if _missing:
                issues.append(
                    f"[openai_defs] 'guiderHelp' tool_name.enum is missing MCP tool names: {sorted(_missing)}"
                )
            if _extra:
                issues.append(
                    f"[openai_defs] 'guiderHelp' tool_name.enum has stale/extra tool names not in MCP_TOOL_NAMES: {sorted(_extra)}"
                )

    return issues


if __name__ == "__main__":
    import sys as _sys

    issues = validate_catalog() + validate_openai_function_defs()
    if issues:
        print(f"CATALOG validation: {len(issues)} issue(s) found:")
        for issue in issues:
            print(f"  {issue}")
        _sys.exit(1)
    else:
        print(f"CATALOG validation: OK ({len(CATALOG)} commands, no issues)")
