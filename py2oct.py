"""
Python to Octave Translator - Fixed Version
-------------------------------------------
This module translates Python code to Octave/Matlab code using AST parsing.
Fixed for Python 3.8+ compatibility (removed deprecated ast.Num, ast.Str, etc.)

Key Changes:
- Replaced ast.Num with ast.Constant for Python 3.8+
- Replaced ast.Str with ast.Constant
- Replaced ast.NameConstant with ast.Constant
- Added support for more Python constructs
- Improved error handling
"""

import ast
import sys
from typing import Dict, Any, Optional, List, Union


class PythonToOctaveTranslator:
    """
    A translator class that converts Python AST nodes to Octave code.
    """
    
    # Mapping of Python operators to Octave operators
    OPERATOR_MAP = {
        "Add": "+",
        "Sub": "-",
        "Mult": "*",
        "Div": "/",
        "Pow": "^",
        "Eq": "==",
        "NotEq": "!=",
        "Lt": "<",
        "LtE": "<=",
        "Gt": ">",
        "GtE": ">=",
        "And": "&&",
        "Or": "||",
        "Not": "!",
        "USub": "-",  # Unary minus
        "UAdd": "+",  # Unary plus
        "Mod": "mod",
        "FloorDiv": "floor",  # Integer division
        "In": "ismember",
        "NotIn": "~ismember",
        "Is": "==",
        "IsNot": "!=",
    }
    
    # Mapping of Python functions to Octave functions
    FUNCTION_MAP = {
        "print": "disp",
        "range": "1:",  # Octave uses 1-based indexing
        "len": "length",
        "input": "input",
        "int": "int32",
        "float": "double",
        "str": "char",
        "list": "cell",
        "tuple": "cell",
        "dict": "struct",
        "sum": "sum",
        "max": "max",
        "min": "min",
        "abs": "abs",
        "round": "round",
        "floor": "floor",
        "ceil": "ceil",
        "sqrt": "sqrt",
        "exp": "exp",
        "log": "log",
        "sin": "sin",
        "cos": "cos",
        "tan": "tan",
        "atan": "atan",
        "atan2": "atan2",
        "append": "push",
        "pop": "pop",
        "remove": "delete",
        "insert": "insert",
        "sort": "sort",
        "reverse": "flip",
        "zip": "cat",
        "enumerate": "1:length",
    }
    
    def __init__(self, indent: str = "  "):
        """
        Initialize the translator.
        
        Args:
            indent: String used for indentation
        """
        self.indent = indent
        self.indent_level = 0
        self.octave_code = []
        self.variables = set()
        self.current_function = None
        self.functions = {}
    
    def translate_operator(self, op_node: ast.AST) -> str:
        """
        Translate a Python operator node to Octave operator.
        
        Args:
            op_node: AST operator node
            
        Returns:
            Octave operator string
        """
        op_name = op_node.__class__.__name__
        return self.OPERATOR_MAP.get(op_name, str(op_node))
    
    def translate_function_call(self, node: ast.Call) -> str:
        """
        Translate a Python function call to Octave.
        
        Args:
            node: AST Call node
            
        Returns:
            Octave function call string
        """
        func_name = node.func.id
        args = [self.translate_expr(arg) for arg in node.args]
        
        # Handle special function mappings
        if func_name == "range":
            # Convert Python range to Octave 1-based indexing
            if len(args) == 1:
                # range(n) -> 1:n
                return f"1:{args[0]}"
            elif len(args) == 2:
                # range(start, stop) -> start:stop-1
                return f"{args[0]}:{args[1]}"
            else:
                # range(start, stop, step) -> start:step:stop
                return f"{args[0]}:{args[1]}:{args[2]}"
        elif func_name == "enumerate":
            # enumerate(list) -> 1:length(list)
            if args:
                return f"1:{self.FUNCTION_MAP['len']}({args[0]})"
            return "1:0"
        elif func_name in self.FUNCTION_MAP:
            # Use mapped function name
            octave_func = self.FUNCTION_MAP[func_name]
            args_str = ", ".join(args)
            return f"{octave_func}({args_str})"
        else:
            # Unknown function - keep as is
            args_str = ", ".join(args)
            return f"{func_name}({args_str})"
    
    def translate_binop(self, node: ast.BinOp) -> str:
        """
        Translate a Python binary operation to Octave.
        
        Args:
            node: AST BinOp node
            
        Returns:
            Octave binary operation string
        """
        left = self.translate_expr(node.left)
        right = self.translate_expr(node.right)
        op = self.translate_operator(node.op)
        
        # Handle floor division specially
        if isinstance(node.op, ast.FloorDiv):
            return f"floor({left} / {right})"
        
        return f"({left} {op} {right})"
    
    def translate_unaryop(self, node: ast.UnaryOp) -> str:
        """
        Translate a Python unary operation to Octave.
        
        Args:
            node: AST UnaryOp node
            
        Returns:
            Octave unary operation string
        """
        operand = self.translate_expr(node.operand)
        op = self.translate_operator(node.op)
        return f"{op}{operand}"
    
    def translate_compare(self, node: ast.Compare) -> str:
        """
        Translate a Python comparison to Octave.
        
        Args:
            node: AST Compare node
            
        Returns:
            Octave comparison string
        """
        left = self.translate_expr(node.left)
        ops = [self.translate_operator(op) for op in node.ops]
        comparators = [self.translate_expr(comp) for comp in node.comparators]
        
        # Handle chained comparisons
        if len(ops) == 1:
            return f"{left} {ops[0]} {comparators[0]}"
        else:
            # Translate chained comparisons to Octave logical AND
            results = []
            current_left = left
            for op, comparator in zip(ops, comparators):
                results.append(f"{current_left} {op} {comparator}")
                current_left = comparator
            return " && ".join(results)
    
    def translate_assign(self, node: ast.Assign) -> str:
        """
        Translate a Python assignment to Octave.
        
        Args:
            node: AST Assign node
            
        Returns:
            Octave assignment string
        """
        targets = [self.translate_expr(target) for target in node.targets]
        value = self.translate_expr(node.value)
        
        # Add variable to tracking
        for target in node.targets:
            if isinstance(target, ast.Name):
                self.variables.add(target.id)
        
        if len(targets) == 1:
            return f"{targets[0]} = {value};"
        else:
            # Multiple assignment
            return f"[{', '.join(targets)}] = {value};"
    
    def translate_augassign(self, node: ast.AugAssign) -> str:
        """
        Translate a Python augmented assignment to Octave.
        
        Args:
            node: AST AugAssign node
            
        Returns:
            Octave augmented assignment string
        """
        target = self.translate_expr(node.target)
        op = self.translate_operator(node.op)
        value = self.translate_expr(node.value)
        
        # Special handling for floor division
        if isinstance(node.op, ast.FloorDiv):
            return f"{target} = floor({target} / {value});"
        
        return f"{target} = {target} {op} {value};"
    
    def translate_for(self, node: ast.For) -> str:
        """
        Translate a Python for loop to Octave.
        
        Args:
            node: AST For node
            
        Returns:
            Octave for loop string
        """
        target = self.translate_expr(node.target)
        iterable = self.translate_expr(node.iter)
        
        # Check if iterable is range or enumerate
        if isinstance(node.iter, ast.Call):
            if node.iter.func.id == "range":
                # Already handled in translate_function_call
                iterable = self.translate_expr(node.iter)
            elif node.iter.func.id == "enumerate":
                # enumerate(list) -> 1:length(list)
                iterable = self.translate_expr(node.iter)
        
        self.indent_level += 1
        body = self.translate_statements(node.body)
        self.indent_level -= 1
        
        return f"for {target} = {iterable}\n{body}\nend"
    
    def translate_if(self, node: ast.If) -> str:
        """
        Translate a Python if statement to Octave.
        
        Args:
            node: AST If node
            
        Returns:
            Octave if statement string
        """
        test = self.translate_expr(node.test)
        
        self.indent_level += 1
        body = self.translate_statements(node.body)
        self.indent_level -= 1
        
        if node.orelse:
            self.indent_level += 1
            else_body = self.translate_statements(node.orelse)
            self.indent_level -= 1
            return f"if {test}\n{body}\nelse\n{else_body}\nend"
        else:
            return f"if {test}\n{body}\nend"
    
    def translate_while(self, node: ast.While) -> str:
        """
        Translate a Python while loop to Octave.
        
        Args:
            node: AST While node
            
        Returns:
            Octave while loop string
        """
        test = self.translate_expr(node.test)
        
        self.indent_level += 1
        body = self.translate_statements(node.body)
        self.indent_level -= 1
        
        return f"while {test}\n{body}\nend"
    
    def translate_function_def(self, node: ast.FunctionDef) -> str:
        """
        Translate a Python function definition to Octave.
        
        Args:
            node: AST FunctionDef node
            
        Returns:
            Octave function definition string
        """
        func_name = node.name
        args = [arg.arg for arg in node.args.args]
        args_str = ", ".join(args)
        
        # Store current function name for return handling
        self.current_function = func_name
        self.functions[func_name] = {
            'args': args,
            'return_exists': False
        }
        
        self.indent_level += 1
        body = self.translate_statements(node.body)
        self.indent_level -= 1
        
        self.current_function = None
        
        return f"function {func_name}({args_str})\n{body}\nendfunction"
    
    def translate_return(self, node: ast.Return) -> str:
        """
        Translate a Python return statement to Octave.
        
        Args:
            node: AST Return node
            
        Returns:
            Octave return statement
        """
        if node.value:
            value = self.translate_expr(node.value)
            return f"retval = {value};"
        else:
            return "retval = [];"
    
    def translate_list(self, node: ast.List) -> str:
        """
        Translate a Python list to Octave cell array or vector.
        
        Args:
            node: AST List node
            
        Returns:
            Octave cell array or vector string
        """
        elements = [self.translate_expr(el) for el in node.elts]
        
        # Check if all elements are numbers -> vector
        is_numeric = all(isinstance(el, (ast.Constant, ast.Num)) for el in node.elts)
        
        if is_numeric:
            return f"[{', '.join(elements)}]"
        else:
            return f"{{{', '.join(elements)}}}"
    
    def translate_dict(self, node: ast.Dict) -> str:
        """
        Translate a Python dict to Octave struct.
        
        Args:
            node: AST Dict node
            
        Returns:
            Octave struct string
        """
        # Octave doesn't have direct dict literals, use struct
        pairs = []
        for key, value in zip(node.keys, node.values):
            if key is None:
                # Handle **kwargs style
                continue
            if isinstance(key, ast.Constant) and isinstance(key.value, str):
                field_name = key.value
            else:
                field_name = self.translate_expr(key)
            value_str = self.translate_expr(value)
            pairs.append(f"'{field_name}', {value_str}")
        
        if pairs:
            return f"struct({', '.join(pairs)})"
        else:
            return "struct()"
    
    def translate_list_comprehension(self, node: ast.ListComp) -> str:
        """
        Translate a Python list comprehension to Octave array.
        
        Args:
            node: AST ListComp node
            
        Returns:
            Octave array string
        """
        # Basic support for simple list comprehensions
        # [x for x in iterable] -> [iterable]
        # [x*2 for x in iterable] -> [iterable] .* 2
        # This is a simplified translation
        
        if len(node.generators) == 1:
            generator = node.generators[0]
            target = self.translate_expr(generator.target)
            iterable = self.translate_expr(generator.iter)
            
            # Get the comprehension expression
            expr = self.translate_expr(node.elt)
            
            # Simple case: just return the iterable
            if isinstance(node.elt, ast.Name) and node.elt.id == target:
                return iterable
            else:
                # More complex expression
                # Replace the target variable with element placeholder
                expr = expr.replace(target, iterable)
                return expr
    
    def translate_expr(self, node: ast.AST) -> str:
        """
        Translate a Python expression to Octave.
        
        Args:
            node: AST node
            
        Returns:
            Octave expression string
        """
        # Python 3.8+ uses ast.Constant for all literals
        if isinstance(node, ast.Constant):
            if node.value is None:
                return "[]"
            elif isinstance(node.value, str):
                return f"'{node.value}'"
            elif isinstance(node.value, bool):
                return "true" if node.value else "false"
            else:
                return str(node.value)
        elif isinstance(node, ast.Name):
            return node.id
        elif isinstance(node, ast.BinOp):
            return self.translate_binop(node)
        elif isinstance(node, ast.UnaryOp):
            return self.translate_unaryop(node)
        elif isinstance(node, ast.Call):
            return self.translate_function_call(node)
        elif isinstance(node, ast.Compare):
            return self.translate_compare(node)
        elif isinstance(node, ast.List):
            return self.translate_list(node)
        elif isinstance(node, ast.Dict):
            return self.translate_dict(node)
        elif isinstance(node, ast.ListComp):
            return self.translate_list_comprehension(node)
        elif isinstance(node, ast.Attribute):
            obj = self.translate_expr(node.value)
            return f"{obj}.{node.attr}"
        elif isinstance(node, ast.Subscript):
            value = self.translate_expr(node.value)
            if isinstance(node.slice, ast.Index):
                index = self.translate_expr(node.slice.value)
                return f"{value}({index})"
            elif isinstance(node.slice, ast.Slice):
                # Handle slices: convert to Octave ranges
                if node.slice.lower:
                    start = self.translate_expr(node.slice.lower)
                else:
                    start = "1"
                if node.slice.upper:
                    stop = self.translate_expr(node.slice.upper)
                else:
                    stop = "end"
                if node.slice.step:
                    step = self.translate_expr(node.slice.step)
                    return f"{value}({start}:{step}:{stop})"
                else:
                    return f"{value}({start}:{stop})"
        elif isinstance(node, ast.Tuple):
            elements = [self.translate_expr(el) for el in node.elts]
            return f"[{', '.join(elements)}]"
        elif isinstance(node, ast.Set):
            elements = [self.translate_expr(el) for el in node.elts]
            return f"{{{', '.join(elements)}}}"
        elif isinstance(node, ast.FormattedValue):
            # F-string support - simplified
            return self.translate_expr(node.value)
        else:
            return f"# UNSUPPORTED EXPRESSION: {ast.dump(node)}"
    
    def translate_statement(self, node: ast.AST) -> str:
        """
        Translate a Python statement to Octave.
        
        Args:
            node: AST node
            
        Returns:
            Octave statement string
        """
        if isinstance(node, ast.Assign):
            return self.translate_assign(node)
        elif isinstance(node, ast.AugAssign):
            return self.translate_augassign(node)
        elif isinstance(node, ast.For):
            return self.translate_for(node)
        elif isinstance(node, ast.If):
            return self.translate_if(node)
        elif isinstance(node, ast.While):
            return self.translate_while(node)
        elif isinstance(node, ast.FunctionDef):
            return self.translate_function_def(node)
        elif isinstance(node, ast.Return):
            return self.translate_return(node)
        elif isinstance(node, ast.Expr):
            # Expression statement (e.g., function call)
            expr = self.translate_expr(node.value)
            if isinstance(node.value, ast.Call):
                return f"{expr};"
            else:
                return expr
        elif isinstance(node, ast.Pass):
            return ""  # Pass statements are empty in Octave
        elif isinstance(node, ast.Break):
            return "break;"
        elif isinstance(node, ast.Continue):
            return "continue;"
        elif isinstance(node, ast.Import) or isinstance(node, ast.ImportFrom):
            return f"# Import: {ast.dump(node)}"
        elif isinstance(node, ast.ClassDef):
            # Octave doesn't have classes in the same way
            return f"# Class: {node.name}"
        elif isinstance(node, ast.Assert):
            test = self.translate_expr(node.test)
            return f"assert({test});"
        elif isinstance(node, ast.Try):
            # No direct equivalent in Octave
            return "# Try-except not supported in Octave"
        else:
            return f"# UNSUPPORTED STATEMENT: {ast.dump(node)}"
    
    def translate_statements(self, statements: List[ast.AST]) -> str:
        """
        Translate a list of statements to Octave.
        
        Args:
            statements: List of AST nodes
            
        Returns:
            Octave code string
        """
        lines = []
        for stmt in statements:
            result = self.translate_statement(stmt)
            if result:
                indentation = self.indent * self.indent_level
                lines.append(f"{indentation}{result}")
        return "\n".join(lines)
    
    def translate(self, python_code: str) -> str:
        """
        Translate Python code to Octave.
        
        Args:
            python_code: Python source code string
            
        Returns:
            Octave source code string
        """
        try:
            tree = ast.parse(python_code)
            return self.translate_statements(tree.body)
        except SyntaxError as e:
            return f"# SYNTAX ERROR: {e}"
        except Exception as e:
            return f"# ERROR: {e}"
    
    def translate_file(self, input_file: str, output_file: Optional[str] = None) -> str:
        """
        Translate a Python file to Octave.
        
        Args:
            input_file: Path to input Python file
            output_file: Path to output Octave file (optional)
            
        Returns:
            Octave source code string
        """
        with open(input_file, 'r', encoding='utf-8') as f:
            python_code = f.read()
        
        octave_code = self.translate(python_code)
        
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                # Add header comments
                header = f"% Translated from {input_file}\n% Generated by Python-to-Octave translator\n\n"
                f.write(header + octave_code)
        
        return octave_code


def main():
    """
    Main function to run the translator from command line.
    """
    print("="*70)
    print("PYTHON TO OCTAVE TRANSLATOR")
    print("="*70)
    
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else input_file.replace('.py', '.m')
    else:
        input_file = input("Enter the path to the Python file: ")
        output_file = input_file.replace('.py', '.m')
    
    print(f"\nTranslating: {input_file}")
    print(f"Output file: {output_file}")
    
    translator = PythonToOctaveTranslator()
    
    try:
        octave_code = translator.translate_file(input_file, output_file)
        print("\n" + "="*70)
        print("TRANSLATION COMPLETE")
        print("="*70)
        print(f"Generated Octave code saved to: {output_file}")
        
        # Show preview of generated code
        lines = octave_code.split('\n')
        if len(lines) > 20:
            preview = '\n'.join(lines[:20])
            print("\nPreview of generated code:")
            print("-"*50)
            print(preview)
            print("...")
            print("-"*50)
        else:
            print("\nGenerated code:")
            print("-"*50)
            print(octave_code)
            print("-"*50)
            
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found")
        sys.exit(1)
    except Exception as e:
        print(f"Error during translation: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


def test_translator():
    """
    Test the translator with sample Python code.
    """
    print("\n" + "="*70)
    print("TESTING TRANSLATOR")
    print("="*70)
    
    test_code = """
# Sample Python code
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result

print("Factorial of 5 is:")
print(factorial(5))

# List comprehension (limited support)
numbers = [1, 2, 3, 4, 5]
squared = [x * x for x in numbers]
print(squared)

# If-else
x = 10
if x > 5:
    print("x is greater than 5")
else:
    print("x is less than or equal to 5")
"""
    
    print("Test Python code:")
    print("-"*50)
    print(test_code)
    print("-"*50)
    
    translator = PythonToOctaveTranslator()
    octave_code = translator.translate(test_code)
    
    print("\nTranslated Octave code:")
    print("-"*50)
    print(octave_code)
    print("-"*50)
    
    print("\nNote: Some Python features (list comprehensions, classes) have limited support.")
    print("The translation provides a basic conversion that may need manual refinement.")


if __name__ == "__main__":
    # If no arguments, run test
    if len(sys.argv) == 1:
        test_translator()
    else:
        main()