"""
pysh/main.py
============
Main entry point for the pysh shell.
Implements the core read-eval-print loop (REPL).
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from utils.parser import parse_command
from utils.executor import CommandExecutor
from commands.core import BUILTINS as CORE_BUILTINS
from commands.system import BUILTINS as SYSTEM_BUILTINS

BUILTINS = {**CORE_BUILTINS, **SYSTEM_BUILTINS}


class Pysh:
    """
    Main shell class implementing the read-eval-print loop.
    """
    
    def __init__(self):
        self.running = True
        self.executor = CommandExecutor(BUILTINS)
    
    def get_prompt(self):
        """
        Generate the shell prompt in format: user@group:cwd$
        
        Returns:
            str: Formatted prompt string
        """
        user = os.environ.get('USER', os.environ.get('USERNAME', 'user'))
        cwd = os.getcwd()
        home = os.path.expanduser('~')
        
        if cwd.startswith(home):
            cwd = '~' + cwd[len(home):]
        
        return f"{user}@pysh:{cwd}$ "
    
    def read(self):
        """
        Read input from the user.
        
        Returns:
            str: User input or None on EOF
        """
        try:
            return input(self.get_prompt())
        except EOFError:
            print()
            return None
        except KeyboardInterrupt:
            print()
            return None
    
    def eval(self, command, args):
        """
        Evaluate a command.
        
        Args:
            command: Command name
            args: List of arguments
            
        Returns:
            int: Return code
        """
        if not command:
            return 0
        
        if command in BUILTINS:
            return BUILTINS[command](args)
        
        return self.executor._run_external(command, args)
    
    def print_result(self, return_code):
        """
        Optionally print the result of a command.
        Currently unused but available for future expansion.
        
        Args:
            return_code: The return code from the command
        """
        pass
    
    def loop(self):
        """
        Main shell loop - continuously prompt, read, evaluate.
        Handles Ctrl+C gracefully without exiting.
        """
        print("Welcome to pysh - Type 'help' for available commands")
        print()
        
        while self.running:
            try:
                line = self.read()
                
                if line is None:
                    break
                
                command, args = parse_command(line)
                
                if command is None:
                    continue
                
                return_code = self.eval(command, args)
                
            except KeyboardInterrupt:
                print()
                continue
            except EOFError:
                print("\nLogout")
                break
        
        print("Goodbye!")


def main():
    """
    Entry point for the shell.
    """
    shell = Pysh()
    shell.loop()


if __name__ == '__main__':
    main()
