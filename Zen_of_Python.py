"""
The Zen of Python and Python Easter Eggs
----------------------------------------
This module explores Python's philosophical principles and hidden features.

The Zen of Python (import this) and the antigravity module are famous Python easter eggs
that demonstrate the language's playful and thoughtful nature.
"""

import this
import antigravity
import webbrowser
import subprocess
import sys


def display_zen_of_python():
    """
    Display The Zen of Python by Tim Peters.
    
    This is a collection of 20 guiding principles for writing computer programs
    in Python. They are displayed when you run 'import this'.
    
    The Zen emphasizes:
    - Readability and clarity
    - Simplicity over complexity  
    - Practicality over purity
    - Explicit over implicit code
    
    Returns:
        None (prints the Zen of Python to console)
    """
    print("="*70)
    print("THE ZEN OF PYTHON")
    print("="*70)
    print(this.s)  # 'this' module contains the Zen text
    print("="*70)


def explore_antigravity():
    """
    Explore the antigravity module - a fun Python easter egg.
    
    The antigravity module opens a web browser to the xkcd comic #353,
    which humorously suggests that Python has antigravity capabilities.
    
    This is a reference to a famous xkcd comic where the character
    uses Python to fly by importing the antigravity module.
    
    The module also includes a 'fly()' function that simulates flying,
    though it's just for humor and doesn't actually do anything.
    
    Returns:
        None (opens web browser)
    """
    print("\n" + "="*70)
    print("ANTIGRAVITY MODULE")
    print("="*70)
    print("Opening xkcd comic #353: 'Python'")
    print("https://xkcd.com/353/")
    print("'You're flying! How?'\n'I learned Python!'")
    print("="*70)
    
    try:
        # Open the xkcd comic in the default browser
        webbrowser.open('https://xkcd.com/353/')
        print("Comic opened in your browser!")
    except Exception as e:
        print(f"Could not open browser: {e}")
        print("You can manually visit: https://xkcd.com/353/")


def list_all_easter_eggs():
    """
    Display a comprehensive list of Python easter eggs and hidden features.
    
    Returns:
        A string containing information about various Python easter eggs
    """
    easter_eggs = {
        "import this": "Displays The Zen of Python",
        "import antigravity": "Opens xkcd comic about Python",
        "__import__('antigravity')": "Alternative way to import antigravity",
        "import __hello__": "Prints 'Hello world!' (Python 2 legacy)",
        "from __future__ import braces": "Syntax error - joke about C-style braces",
        "import carpentry": "Alternative to antigravity (same as antigravity)",
        "1_000_000": "Underscores in numeric literals for readability",
        "help()": "Interactive help system (then type 'help' or 'topics')",
        "dir(__builtins__)": "View all built-in functions and objects",
        "0xDEADBEEF": "Hexadecimal literal (used in jokes)",
        ">>> 0.1 + 0.2 == 0.3": "Returns False - demonstrates floating point",
        ">>> 0.1 + 0.2": "Returns 0.30000000000000004",
        ">>> 10**100": "Arbitrary precision integers",
        ">>> True + True": "Returns 2 - booleans are subclass of int"
    }
    
    print("\n" + "="*70)
    print("PYTHON EASTER EGGS AND HIDDEN FEATURES")
    print("="*70)
    
    for egg, description in easter_eggs.items():
        print(f"  {egg:30} - {description}")
    print("="*70)


def demonstrate_zen_principles():
    """
    Demonstrate how The Zen of Python principles apply to coding practices.
    
    Shows examples of code that follows or violates Zen principles.
    """
    print("\n" + "="*70)
    print("ZEN OF PYTHON - PRACTICAL EXAMPLES")
    print("="*70)
    
    examples = [
        ("Beautiful is better than ugly", 
         "Good: 'if user_active and has_permission:'", 
         "Bad: 'if active == True and permission == True:'"),
        
        ("Explicit is better than implicit",
         "Good: 'def calculate_sum(numbers):'",
         "Bad: 'def process(data):' # unclear what it does"),
        
        ("Simple is better than complex",
         "Good: 'sum([x for x in numbers if x > 0])'",
         "Bad: 'total = 0; for i in range(len(numbers)): if numbers[i] > 0: total += numbers[i]'"),
        
        ("Readability counts",
         "Good: 'is_valid = age >= 18 and has_license'",
         "Bad: 'v = a > 17 and l' # cryptic variable names"),
        
        ("Errors should never pass silently",
         "Good: 'try: divide(x, y); except ZeroDivisionError: handle_error()'",
         "Bad: 'try: divide(x, y); except: pass' # ignores all errors"),
        
        ("There should be one obvious way to do it",
         "Good: 'list.reverse()' or 'reversed(list)' for iteration",
         "Bad: Many different ways to reverse a list without clear preference")
    ]
    
    for principle, good, bad in examples:
        print(f"\n★ {principle}:")
        print(f"  ✓ {good}")
        print(f"  ✗ {bad}")


def python_philosophy_quiz():
    """
    A fun quiz about The Zen of Python.
    
    Tests knowledge of Python's design philosophy through interactive questions.
    """
    print("\n" + "="*70)
    print("ZEN OF PYTHON QUIZ")
    print("="*70)
    print("Test your knowledge of Python's philosophy!\n")
    
    questions = [
        {
            "question": "Which is better according to the Zen of Python?",
            "options": ["A) Ugly but fast", "B) Beautiful but slow", "C) Beautiful is better than ugly", "D) Fast is all that matters"],
            "answer": "C",
            "explanation": "The Zen states: 'Beautiful is better than ugly.'"
        },
        {
            "question": "What should errors do?",
            "options": ["A) Always crash the program", "B) Never pass silently", "C) Be ignored", "D) Print to console"],
            "answer": "B",
            "explanation": "The Zen states: 'Errors should never pass silently.'"
        },
        {
            "question": "How many obvious ways should there be to do something?",
            "options": ["A) One obvious way", "B) Multiple ways", "C) As many as possible", "D) No way"],
            "answer": "A",
            "explanation": "The Zen states: 'There should be one-- and preferably only one --obvious way to do it.'"
        }
    ]
    
    score = 0
    for i, q in enumerate(questions, 1):
        print(f"\nQuestion {i}: {q['question']}")
        for option in q['options']:
            print(f"  {option}")
        
        # In a real implementation, we'd use input(), but for demo we'll show answers
        answer = "C" if i == 1 else ("B" if i == 2 else "A")
        print(f"\n  Answer: {q['answer']} - {q['explanation']}")
        if answer == q['answer']:
            score += 1
            print("  ✓ Correct!")
        else:
            print("  ✗ Oops, that's not right.")
    
    print(f"\nScore: {score}/{len(questions)}")
    if score == len(questions):
        print("★ You're a Python philosopher! ★")
    else:
        print("Read 'import this' again to learn more!")


if __name__ == "__main__":
    # Display the Zen of Python
    display_zen_of_python()
    
    # Explore the antigravity module
    explore_antigravity()
    
    # List all Python easter eggs
    list_all_easter_eggs()
    
    # Demonstrate Zen principles in practice
    demonstrate_zen_principles()
    
    # Take the Zen quiz
    python_philosophy_quiz()
    
    # Final message
    print("\n" + "="*70)
    print("REMEMBER: The Zen of Python is a guide, not a strict set of rules.")
    print("As it says: 'Although practicality beats purity.'")
    print("Happy Python coding! 🐍✨")
    print("="*70)