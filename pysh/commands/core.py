"""
pysh/builtins/core.py
=====================
Core built-in commands implemented in pure Python.
These commands are handled internally rather than spawning external processes.
"""

import os
import sys
from pathlib import Path


def builtin_cd(args):
    """
    Change the current working directory.
    Usage: cd <path>
    """
    if not args:
        home = os.path.expanduser("~")
        target = home
    elif len(args) == 1:
        target = args[0]
    else:
        print("cd: too many arguments", file=sys.stderr)
        return 1
    
    try:
        os.chdir(target)
    except FileNotFoundError:
        print(f"cd: {target}: No such file or directory", file=sys.stderr)
        return 1
    except NotADirectoryError:
        print(f"cd: {target}: Not a directory", file=sys.stderr)
        return 1
    except PermissionError:
        print(f"cd: {target}: Permission denied", file=sys.stderr)
        return 1
    
    return 0


def builtin_pwd(args):
    """
    Print the current working directory.
    Usage: pwd
    """
    print(os.getcwd())
    return 0


def builtin_echo(args):
    """
    Print text to stdout.
    Usage: echo <text>
    """
    print(' '.join(args))
    return 0


def builtin_help(args):
    """
    Display help information for built-in commands.
    Usage: help
    """
    help_text = """
Available built-in commands:
  cd <path>       Change directory
  pwd             Print working directory
  echo <text>     Print text to stdout
  help            Show this help message
  exit            Exit the shell
  procinfo <pid>  Show process information (requires psutil)

External commands are also available.
    """
    print(help_text.strip())
    return 0


def builtin_exit(args):
    """
    Exit the shell.
    Usage: exit [code]
    """
    if args:
        try:
            code = int(args[0])
        except ValueError:
            print(f"exit: invalid exit code: {args[0]}", file=sys.stderr)
            code = 1
    else:
        code = 0
    
    sys.exit(code)


BUILTINS = {
    'cd': builtin_cd,
    'pwd': builtin_pwd,
    'echo': builtin_echo,
    'help': builtin_help,
    'exit': builtin_exit,
}
