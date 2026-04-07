"""
pysh/utils/executor.py
======================
Command execution utilities.
Handles running external commands via subprocess.
"""

import subprocess
import sys
import os
from pathlib import Path


class CommandExecutor:
    """
    Handles execution of external commands.
    Uses subprocess.Popen without shell=True for security.
    """
    
    def __init__(self, builtins):
        """
        Initialize executor with reference to built-in commands.
        
        Args:
            builtins: Dictionary mapping command names to functions
        """
        self.builtins = builtins
    
    def execute(self, command, args):
        """
        Execute a command - either built-in or external.
        
        Args:
            command: Command name (string)
            args: List of arguments
            
        Returns:
            int: Return code (0 for success, non-zero for error)
        """
        if not command:
            return 0
        
        if command in self.builtins:
            return self.builtins[command](args)
        
        return self._run_external(command, args)
    
    def _run_external(self, command, args):
        """
        Run an external command using subprocess.
        Does NOT use shell=True for security.
        
        Args:
            command: Command name
            args: List of arguments
            
        Returns:
            int: Return code from the process
        """
        try:
            result = subprocess.run(
                [command] + args,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            if result.stdout:
                print(result.stdout, end='')
            if result.stderr:
                print(result.stderr, end='', file=sys.stderr)
            return result.returncode
            
        except FileNotFoundError:
            print(f"pysh: {command}: command not found", file=sys.stderr)
            return 127
        except PermissionError:
            print(f"pysh: {command}: permission denied", file=sys.stderr)
            return 126
        except Exception as e:
            print(f"pysh: {command}: {e}", file=sys.stderr)
            return 1
