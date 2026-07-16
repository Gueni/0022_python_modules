"""
Directory Tree Printer
----------------------
This module provides functionality to recursively print a directory structure
in a tree-like format, similar to the 'tree' command in Unix/Linux systems.

The implementation uses depth-first traversal to display all files and folders
with proper indentation and tree-branch characters.
"""

import os
import argparse
from typing import Optional, List


def print_tree(startpath: str, indent: str = '', max_depth: Optional[int] = None, 
               current_depth: int = 0, show_hidden: bool = False) -> None:
    """
    Recursively print the directory tree structure starting from the given path.
    
    This function traverses the directory tree in depth-first order and displays
    the structure using ASCII characters to represent tree branches.
    
    Args:
        startpath: The root directory path to start printing from
        indent: String used for indentation (used internally for recursion)
        max_depth: Maximum depth to traverse (None for unlimited)
        current_depth: Current recursion depth (used internally)
        show_hidden: Whether to include hidden files/directories (starting with '.')
    
    Returns:
        None (prints the tree structure to console)
    
    Raises:
        PermissionError: If the program doesn't have permission to read a directory
        NotADirectoryError: If the path exists but is not a directory
        FileNotFoundError: If the path doesn't exist
    
    Example:
        >>> print_tree('/path/to/folder')
        /path/to/folder
        ├── file1.txt
        ├── subfolder
        │   ├── file2.txt
        │   └── subsubfolder
        │       └── file3.txt
        └── file4.txt
    """
    
    # Check if the path exists
    if not os.path.exists(startpath):
        print(f"ERROR: Path does not exist: {startpath}")
        return
    
    # Check if it's a directory
    if not os.path.isdir(startpath):
        print(f"ERROR: '{startpath}' is not a directory")
        return
    
    # Stop recursion if max depth is reached
    if max_depth is not None and current_depth >= max_depth:
        return
    
    try:
        # Get list of items in the directory
        items = os.listdir(startpath)
        
        # Filter hidden files if requested
        if not show_hidden:
            items = [item for item in items if not item.startswith('.')]
        
        # Sort items for consistent output
        items.sort()
        
        # Process each item
        for i, item in enumerate(items):
            path = os.path.join(startpath, item)
            is_last = (i == len(items) - 1)
            
            # Determine the prefix based on position in the list
            prefix = '└── ' if is_last else '├── '
            
            # Print the current item with proper indentation
            print(indent + prefix + item)
            
            # If it's a directory, recurse into it
            if os.path.isdir(path):
                # Determine extension for the next level
                extension = '    ' if is_last else '│   '
                print_tree(path, indent + extension, max_depth, 
                          current_depth + 1, show_hidden)
                
    except PermissionError:
        print(f"{indent}├── [PERMISSION DENIED]")
    except OSError as e:
        print(f"{indent}├── [ERROR: {e}]")


def get_directory_stats(startpath: str) -> dict:
    """
    Get statistics about a directory tree.
    
    Args:
        startpath: The root directory to analyze
        
    Returns:
        A dictionary containing:
        - total_files: Number of files
        - total_dirs: Number of directories
        - total_size: Total size in bytes
    
    Example:
        >>> get_directory_stats('/path/to/folder')
        {'total_files': 42, 'total_dirs': 12, 'total_size': 1572864}
    """
    stats = {'total_files': 0, 'total_dirs': 0, 'total_size': 0}
    
    if not os.path.exists(startpath):
        return stats
    
    for root, dirs, files in os.walk(startpath):
        stats['total_dirs'] += len(dirs)
        stats['total_files'] += len(files)
        
        for file in files:
            filepath = os.path.join(root, file)
            try:
                stats['total_size'] += os.path.getsize(filepath)
            except OSError:
                # Skip files we can't access
                pass
    
    return stats


def print_tree_colored(startpath: str, indent: str = '', max_depth: Optional[int] = None,
                       current_depth: int = 0, show_hidden: bool = False) -> None:
    """
    Print directory tree with color coding for better readability.
    
    Uses ANSI color codes to differentiate between files and directories.
    
    Args:
        startpath: Root directory path
        indent: Indentation string (used internally)
        max_depth: Maximum traversal depth
        current_depth: Current depth (used internally)
        show_hidden: Include hidden files
    
    Note:
        Colors may not work on all terminals or operating systems.
    """
    # ANSI color codes
    BLUE = '\033[94m'      # Blue for directories
    GREEN = '\033[92m'     # Green for files
    RESET = '\033[0m'      # Reset color
    
    if not os.path.exists(startpath):
        print(f"ERROR: Path does not exist: {startpath}")
        return
    
    if not os.path.isdir(startpath):
        print(f"ERROR: '{startpath}' is not a directory")
        return
    
    if max_depth is not None and current_depth >= max_depth:
        return
    
    try:
        items = os.listdir(startpath)
        if not show_hidden:
            items = [item for item in items if not item.startswith('.')]
        items.sort()
        
        for i, item in enumerate(items):
            path = os.path.join(startpath, item)
            is_last = (i == len(items) - 1)
            prefix = '└── ' if is_last else '├── '
            
            # Color the item based on type
            if os.path.isdir(path):
                colored_item = f"{BLUE}{item}{RESET}"
            else:
                colored_item = f"{GREEN}{item}{RESET}"
            
            print(indent + prefix + colored_item)
            
            if os.path.isdir(path):
                extension = '    ' if is_last else '│   '
                print_tree_colored(path, indent + extension, max_depth, 
                                  current_depth + 1, show_hidden)
                
    except PermissionError:
        print(f"{indent}├── [PERMISSION DENIED]")


def parse_arguments():
    """
    Parse command-line arguments for the directory tree printer.
    
    Returns:
        argparse.Namespace: Parsed command-line arguments
    
    Options:
        - path: Target directory path (required)
        - -d, --max-depth: Maximum depth to traverse
        - -H, --hidden: Show hidden files/directories
        - -c, --color: Use colored output
        - -s, --stats: Show directory statistics
    """
    parser = argparse.ArgumentParser(
        description='Print directory tree structure.',
        epilog='Example: python directory_tree.py /path/to/folder --max-depth 3'
    )
    
    parser.add_argument(
        'path',
        help='Path to the directory to visualize'
    )
    
    parser.add_argument(
        '-d', '--max-depth',
        type=int,
        default=None,
        help='Maximum depth to traverse (default: unlimited)'
    )
    
    parser.add_argument(
        '-H', '--hidden',
        action='store_true',
        help='Show hidden files and directories (starting with .)'
    )
    
    parser.add_argument(
        '-c', '--color',
        action='store_true',
        help='Use colored output (ANSI colors)'
    )
    
    parser.add_argument(
        '-s', '--stats',
        action='store_true',
        help='Show directory statistics (files, folders, size)'
    )
    
    return parser.parse_args()


def main():
    """
    Main function to run the directory tree printer from command line.
    """
    args = parse_arguments()
    
    # Print the root directory
    print(f"\n{args.path}")
    
    # Print the tree
    if args.color:
        print_tree_colored(
            args.path, 
            max_depth=args.max_depth, 
            show_hidden=args.hidden
        )
    else:
        print_tree(
            args.path, 
            max_depth=args.max_depth, 
            show_hidden=args.hidden
        )
    
    # Show statistics if requested
    if args.stats:
        print("\n" + "="*50)
        print("DIRECTORY STATISTICS")
        print("="*50)
        stats = get_directory_stats(args.path)
        print(f"Total files:     {stats['total_files']}")
        print(f"Total folders:   {stats['total_dirs']}")
        
        # Format size in human-readable format
        size = stats['total_size']
        if size < 1024:
            size_str = f"{size} B"
        elif size < 1024**2:
            size_str = f"{size/1024:.2f} KB"
        elif size < 1024**3:
            size_str = f"{size/(1024**2):.2f} MB"
        else:
            size_str = f"{size/(1024**3):.2f} GB"
        print(f"Total size:      {size_str}")
        print("="*50)


if __name__ == "__main__":
    # When run as a script, parse arguments and execute
    main()
    
    # For testing without command line arguments:
    # Uncomment the lines below to test with a specific directory
    # test_path = '.'  # Current directory
    # print(f"\n{test_path}")
    # print_tree(test_path, max_depth=2)