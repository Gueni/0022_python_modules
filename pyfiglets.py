#!/usr/bin/env python
# coding=utf-8

"""
PyFiglet Comment Block Generator
---------------------------------
This module generates ASCII art comment blocks using pyfiglet.
Useful for creating decorative headers in code files, documentation, or banners.

Features:
- Generates ASCII art text with various fonts
- Formats output as comment blocks (prefix with #)
- Supports custom fonts and text alignment
- Can save output to files
"""

import pyfiglet
import sys
import argparse
from typing import Optional, List, Tuple


class FigletCommentGenerator:
    """
    A class to generate ASCII art comment blocks for code files.
    
    This class wraps pyfiglet functionality and adds comment formatting,
    making it easy to create decorative headers in various programming languages.
    """
    
    # Supported comment styles for different languages
    COMMENT_STYLES = {
        'python': '#',
        'shell': '#',
        'javascript': '//',
        'c': '//',
        'cpp': '//',
        'java': '//',
        'ruby': '#',
        'perl': '#',
        'php': '//',
        'html': '<!--',
        'css': '/*',
        'sql': '--',
        'matlab': '%',
        'octave': '%',
        'r': '#',
        'go': '//',
        'rust': '//',
        'swift': '//',
        'kotlin': '//',
        'scala': '//',
        'lua': '--',
        'vim': '"',
    }
    
    def __init__(self, font: str = 'slant', comment_style: str = 'python', 
                 width: Optional[int] = None, justify: str = 'left'):
        """
        Initialize the comment generator.
        
        Args:
            font: Pyfiglet font name (default: 'slant')
            comment_style: Language comment style (default: 'python')
            width: Maximum width for the text (optional)
            justify: Text justification ('left', 'center', 'right')
        """
        self.font = font
        self.comment_style = comment_style
        self.width = width
        self.justify = justify
        
        # Get the comment prefix
        self.comment_prefix = self.COMMENT_STYLES.get(comment_style, '#')
        
        # Initialize figlet
        try:
            self.fig = pyfiglet.Figlet(font=font, width=width)
        except pyfiglet.FontNotFound:
            print(f"Warning: Font '{font}' not found. Using default font.")
            self.fig = pyfiglet.Figlet()
    
    @staticmethod
    def list_available_fonts() -> List[str]:
        """
        List all available pyfiglet fonts.
        
        Returns:
            List of font names
        """
        return pyfiglet.FigletFont.getFonts()
    
    @staticmethod
    def list_fonts_by_category() -> dict:
        """
        List fonts grouped by category.
        
        Returns:
            Dictionary with font categories and their fonts
        """
        fonts = pyfiglet.FigletFont.getFonts()
        categories = {
            'Standard': ['standard', 'small', 'banner', 'big', 'block'],
            'Fancy': ['slant', 'script', 'shadow', 'bubble', 'broadway'],
            'Decorative': ['avatar', 'cricket', 'cyberlarge', 'digital', 'doom'],
            'Minimal': ['mini', 'tiny', 'smkeyboard', 'smshadow'],
            'Others': []
        }
        
        for font in fonts:
            categorized = False
            for category, font_list in categories.items():
                if font in font_list:
                    categorized = True
                    break
            if not categorized:
                categories['Others'].append(font)
        
        return categories
    
    def generate_comment_block(self, text: str, 
                               border: bool = False,
                               max_width: Optional[int] = None) -> str:
        """
        Generate a comment block with ASCII art.
        
        Args:
            text: The text to render as ASCII art
            border: Whether to add a border around the comment
            max_width: Maximum width for the block (overrides instance width)
            
        Returns:
            String containing the formatted comment block
        """
        # Render the text
        rendered = self.fig.renderText(text)
        lines = rendered.splitlines()
        
        # Apply justification
        if self.justify != 'left':
            lines = self._justify_lines(lines)
        
        # Apply max width if specified
        if max_width or self.width:
            width = max_width or self.width
            lines = self._wrap_lines(lines, width)
        
        # Build the comment block
        result = []
        
        # Add top border if requested
        if border:
            max_len = max((len(line) for line in lines), default=0)
            border_line = self.comment_prefix + " " + "=" * (max_len + 2)
            result.append(border_line)
        
        # Add the rendered text with comment prefix
        for line in lines:
            if line.strip():  # Only add non-empty lines
                result.append(f"{self.comment_prefix} {line}")
            else:
                result.append(self.comment_prefix)
        
        # Add bottom border if requested
        if border:
            result.append(border_line)
        
        return "\n".join(result)
    
    def _justify_lines(self, lines: List[str]) -> List[str]:
        """
        Justify lines of text.
        
        Args:
            lines: List of text lines
            
        Returns:
            Justified lines
        """
        if not lines:
            return lines
        
        max_len = max((len(line) for line in lines), default=0)
        justified = []
        
        if self.justify == 'center':
            for line in lines:
                padding = (max_len - len(line)) // 2
                justified.append(" " * padding + line)
        elif self.justify == 'right':
            for line in lines:
                padding = max_len - len(line)
                justified.append(" " * padding + line)
        else:  # left
            justified = lines
        
        return justified
    
    def _wrap_lines(self, lines: List[str], width: int) -> List[str]:
        """
        Wrap lines to fit within a maximum width.
        
        Args:
            lines: List of text lines
            width: Maximum width
            
        Returns:
            Wrapped lines
        """
        if not lines or width <= 0:
            return lines
        
        wrapped = []
        for line in lines:
            if len(line) <= width:
                wrapped.append(line)
            else:
                # Simple word wrapping
                words = line.split()
                current_line = ""
                for word in words:
                    if len(current_line) + len(word) + 1 <= width:
                        if current_line:
                            current_line += " " + word
                        else:
                            current_line = word
                    else:
                        if current_line:
                            wrapped.append(current_line)
                        current_line = word
                if current_line:
                    wrapped.append(current_line)
        
        return wrapped
    
    def save_to_file(self, text: str, filename: str, 
                    border: bool = False, max_width: Optional[int] = None) -> None:
        """
        Generate and save the comment block to a file.
        
        Args:
            text: The text to render
            filename: Output filename
            border: Whether to add a border
            max_width: Maximum width for the block
        """
        comment_block = self.generate_comment_block(text, border, max_width)
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(comment_block + "\n")
        print(f"Comment block saved to: {filename}")


def display_font_info():
    """
    Display information about available fonts.
    """
    print("\n" + "="*70)
    print("AVAILABLE PYFIGLET FONTS")
    print("="*70)
    
    categories = FigletCommentGenerator.list_fonts_by_category()
    
    for category, fonts in categories.items():
        if fonts:
            print(f"\n{category}:")
            # Display fonts in rows of 8
            for i in range(0, len(fonts), 8):
                row = fonts[i:i+8]
                print(f"  {' '.join(f'{f:12}' for f in row)}")
    
    print("\n" + "="*70)
    print(f"Total fonts available: {sum(len(fonts) for fonts in categories.values())}")


def create_sample_blocks():
    """
    Create sample comment blocks with different fonts and styles.
    """
    print("\n" + "="*70)
    print("SAMPLE COMMENT BLOCKS")
    print("="*70)
    
    text = "PYMOS"
    examples = [
        ("Standard", "standard"),
        ("Slant", "slant"),
        ("Big", "big"),
        ("Shadow", "shadow"),
        ("Bubble", "bubble"),
    ]
    
    generator = FigletCommentGenerator()
    
    for name, font in examples:
        print(f"\n{name} font ({font}):")
        print("-"*50)
        generator.font = font
        generator.fig = pyfiglet.Figlet(font=font)
        block = generator.generate_comment_block(text, border=True)
        print(block)


def main():
    """
    Main function to run the command-line interface.
    """
    parser = argparse.ArgumentParser(
        description="Generate ASCII art comment blocks using pyfiglet.",
        epilog="Example: python figlet_comments.py -t 'HELLO' -f slant -s javascript"
    )
    
    parser.add_argument(
        '-t', '--text',
        type=str,
        default="PYMOS",
        help='Text to convert to ASCII art (default: "PYMOS")'
    )
    
    parser.add_argument(
        '-f', '--font',
        type=str,
        default='slant',
        help='Font to use (default: "slant")'
    )
    
    parser.add_argument(
        '-s', '--style',
        type=str,
        default='python',
        choices=list(FigletCommentGenerator.COMMENT_STYLES.keys()),
        help='Comment style/language (default: "python")'
    )
    
    parser.add_argument(
        '-b', '--border',
        action='store_true',
        help='Add a border around the comment block'
    )
    
    parser.add_argument(
        '-w', '--width',
        type=int,
        default=None,
        help='Maximum width of the text (default: auto)'
    )
    
    parser.add_argument(
        '-j', '--justify',
        type=str,
        choices=['left', 'center', 'right'],
        default='left',
        help='Text justification (default: "left")'
    )
    
    parser.add_argument(
        '-o', '--output',
        type=str,
        default=None,
        help='Save output to a file'
    )
    
    parser.add_argument(
        '--list-fonts',
        action='store_true',
        help='List all available fonts'
    )
    
    parser.add_argument(
        '--samples',
        action='store_true',
        help='Display sample comment blocks'
    )
    
    args = parser.parse_args()
    
    # Handle special commands
    if args.list_fonts:
        display_font_info()
        return
    
    if args.samples:
        create_sample_blocks()
        return
    
    # Generate the comment block
    try:
        generator = FigletCommentGenerator(
            font=args.font,
            comment_style=args.style,
            width=args.width,
            justify=args.justify
        )
        
        comment_block = generator.generate_comment_block(args.text, args.border)
        
        # Print the result
        print("\n" + "="*70)
        print("GENERATED COMMENT BLOCK")
        print("="*70)
        print(comment_block)
        print("="*70)
        
        # Save to file if requested
        if args.output:
            generator.save_to_file(args.text, args.output, args.border, args.width)
            
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


def figlet_comment_block(text: str, font: str = 'slant', 
                         comment_style: str = 'python',
                         border: bool = False) -> str:
    """
    Quick function to generate a comment block.
    
    Args:
        text: Text to convert to ASCII art
        font: Font to use
        comment_style: Comment style/language
        border: Whether to add a border
        
    Returns:
        Formatted comment block string
    
    Examples:
        >>> figlet_comment_block("HELLO", "slant")
        '#    _   _      _ _'
        '#   | | | | ___| | | ___'
        '#   | |_| |/ _ \\ | |/ _ \\'
        '#   |  _  |  __/ | | (_) |'
        '#   |_| |_|\\___|_|_|\\___/'
    """
    generator = FigletCommentGenerator(font=font, comment_style=comment_style)
    return generator.generate_comment_block(text, border)


if __name__ == "__main__":
    # If no arguments, use the default behavior
    if len(sys.argv) == 1:
        # Default: display sample blocks
        create_sample_blocks()
        
        print("\n" + "="*70)
        print("USAGE EXAMPLES")
        print("="*70)
        print("""
        # Basic usage
        python figlet_comments.py -t "HELLO"
        
        # Use a different font
        python figlet_comments.py -t "WORLD" -f shadow
        
        # Add a border
        python figlet_comments.py -t "CODE" -f big -b
        
        # Save to file
        python figlet_comments.py -t "PROJECT" -f slant -o header.txt
        
        # Use JavaScript comment style
        python figlet_comments.py -t "APP" -f bubble -s javascript
        
        # Center justify
        python figlet_comments.py -t "CENTER" -f standard -j center
        
        # List all fonts
        python figlet_comments.py --list-fonts
        
        # Show samples
        python figlet_comments.py --samples
        """)
        print("="*70)
    else:
        main()