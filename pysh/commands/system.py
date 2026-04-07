"""
pysh/commands/system.py
=======================
System information built-ins.
Phase 2: procinfo - show process information
Phase 4: sysinfo - show system-wide information
"""

import sys
import os

try:
    import psutil
except ImportError:
    psutil = None


def builtin_procinfo(args):
    """
    Show detailed information about a process.
    Usage: procinfo <pid>
    
    Shows: status, memory usage, CPU time, parent PID
    """
    if psutil is None:
        print("procinfo: psutil not installed (run: pip install psutil)", file=sys.stderr)
        return 1
    
    if not args:
        print("procinfo: missing pid argument", file=sys.stderr)
        print("Usage: procinfo <pid>", file=sys.stderr)
        return 1
    
    if len(args) != 1:
        print("procinfo: too many arguments", file=sys.stderr)
        print("Usage: procinfo <pid>", file=sys.stderr)
        return 1
    
    try:
        pid = int(args[0])
    except ValueError:
        print(f"procinfo: '{args[0]}' is not a valid integer", file=sys.stderr)
        return 1
    
    try:
        process = psutil.Process(pid)
    except psutil.NoSuchProcess:
        print(f"procinfo: no such process with pid {pid}", file=sys.stderr)
        return 1
    except psutil.AccessDenied:
        print(f"procinfo: access denied to process {pid}", file=sys.stderr)
        return 1
    
    try:
        name = process.name()
        status = process.status()
        
        memory_info = process.memory_info()
        memory_rss = memory_info.rss
        memory_vms = memory_info.vms
        
        cpu_times = process.cpu_times()
        cpu_user = cpu_times.user
        cpu_system = cpu_times.system
        
        try:
            parent = process.parent()
            parent_pid = parent.pid if parent else "N/A"
            parent_name = parent.name() if parent else "N/A"
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            parent_pid = "N/A"
            parent_name = "N/A"
        
        try:
            create_time = process.create_time()
        except psutil.AccessDenied:
            create_time = None
        
        print(f"Process Information for PID {pid}:")
        print("-" * 40)
        print(f"Name:         {name}")
        print(f"Status:       {status}")
        print(f"Parent PID:   {parent_pid} ({parent_name})")
        print(f"Memory RSS:   {memory_rss:,} bytes ({memory_rss / 1024 / 1024:.2f} MB)")
        print(f"Memory VMS:   {memory_vms:,} bytes ({memory_vms / 1024 / 1024:.2f} MB)")
        print(f"CPU User:     {cpu_user:.2f} seconds")
        print(f"CPU System:   {cpu_system:.2f} seconds")
        if create_time:
            import time
            print(f"Started:      {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(create_time))}")
        
    except psutil.NoSuchProcess:
        print(f"procinfo: process {pid} no longer exists", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"procinfo: error - {e}", file=sys.stderr)
        return 1
    
    return 0


BUILTINS = {
    'procinfo': builtin_procinfo,
}
