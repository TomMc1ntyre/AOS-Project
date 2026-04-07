"""
pysh/utils/parser.py
===================
Command parsing utilities for the shell.
Safely splits input into command and arguments.
"""

import shlex


def parse_command(input_str):
    """
    Parse a shell command string into command and arguments.
    
    Args:
        input_str: Raw input string from user
        
    Returns:
        tuple: (command, arguments_list) or (None, None) if empty input
    """
    if not input_str or not input_str.strip():
        return None, None
    
    parts = input_str.strip().split()
    
    if not parts:
        return None, None
    
    command = parts[0]
    args = parts[1:] if len(parts) > 1 else []
    
    return command, args
