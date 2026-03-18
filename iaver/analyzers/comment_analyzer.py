"""
Python-specific analyzer for AI code detection
"""
import re
import ast
from typing import Dict, List
from .base_analyzer import BaseAnalyzer

class PythonAnalyzer(BaseAnalyzer):
    """Analyzes Python code for AI-generated patterns"""
    
    def __init__(self):
        super().__init__()
        
        # Python-specific AI patterns
        self.python_ai_patterns = [
            r'if\s+__name__\s*==\s*[\'"]__main__[\'"]\s*:',
            r'def\s+main\s*\(\s*\)\s*:',
            r'from\s+typing\s+import',
            r'@\w+\s*\n\s*def',
            r'raise\s+\w+Error\s*\(',
            r'assert\s+\w+\s+is\s+not\s+None',
            r'try:\s*\n.*except\s+.*:\s*\n.*pass'
        ]
    
    def get_language_extensions(self) -> List[str]:
        return ['.py']
    
    def extract_comments(self, code: str) -> List[str]:
        """Extract Python comments and docstrings"""
        comments = []
        lines = code.split('\n')
        
        # Single line comments
        for line in lines:
            line = line.strip()
            if line.startswith('#'):
                comments.append(line)
            elif '#' in line and not any(q in line[:line.index('#')] for q in ['"', "'"]):
                comment_part = line[line.index('#'):]
                comments.append(comment_part)
        
        # Docstrings
        try:
            tree = ast.parse(code)
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                    if (node.body and 
                        isinstance(node.body[0], ast.Expr) and
                        isinstance(node.body[0].value, ast.Constant) and
                        isinstance(node.body[0].value.value, str)):
                        comments.append(node.body[0].value.value)
        except:
            pass
        
        return comments
    
    def extract_function_names(self, code: str) -> List[str]:
        """Extract Python function names using AST"""
        try:
            tree = ast.parse(code)
            functions = []
            
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    functions.append(node.name)
            
            return functions
        except:
            # Fallback to regex
            return re.findall(r'def\s+(\w+)\s*\(', code)
    
    def extract_variable_names(self, code: str) -> List[str]:
        """Extract Python variable names using AST"""
        try:
            tree = ast.parse(code)
            variables = []
            
            for node in ast.walk(tree):
                if isinstance(node, ast.Assign):
                    for target in node.targets:
                        if isinstance(target, ast.Name):
                            variables.append(target.id)
            
            return variables
        except:
            # Fallback to regex
            return re.findall(r'^(\w+)\s*=', code, re.MULTILINE)
    
    def get_complexity_indicators(self, code: str) -> Dict[str, int]:
        """Get Python-specific complexity indicators"""
        indicators = {}
        
        try:
            tree = ast.parse(code)
            
            # Count different Python constructs
            indicators['functions'] = len([n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)])
            indicators['classes'] = len([n for n in ast.walk(tree) if isinstance(n, ast.ClassDef)])
            indicators['imports'] = len([n for n in ast.walk(tree) if isinstance(n, (ast.Import, ast.ImportFrom))])
            indicators['try_except'] = len([n for n in ast.walk(tree) if isinstance(n, ast.Try)])
            indicators['loops'] = len([n for n in ast.walk(tree) if isinstance(n, (ast.For, ast.While))])
            indicators['conditionals'] = len([n for n in ast.walk(tree) if isinstance(n, ast.If)])
            indicators['decorators'] = sum(len(getattr(n, 'decorator_list', [])) for n in ast.walk(tree))
            
        except:
            # Fallback to regex counting
            indicators['functions'] = len(re.findall(r'def\s+\w+', code))
            indicators['classes'] = len(re.findall(r'class\s+\w+', code))
            indicators['imports'] = len(re.findall(r'(?:import|from)\s+', code))
            indicators['try_except'] = len(re.findall(r'try:', code))
            indicators['loops'] = len(re.findall(r'(?:for|while)\s+', code))
            indicators['conditionals'] = len(re.findall(r'if\s+', code))
            indicators['decorators'] = len(re.findall(r'@\w+', code))
        
        return indicators
    
    def analyze_type_hints(self, code: str) -> float:
        """Analyze usage of type hints (AI loves type hints)"""
        type_hint_patterns = [
            r':\s*\w+(?:\[\w+\])?\s*=',  # Variable annotations
            r'def\s+\w+\([^)]*:\s*\w+',   # Function parameter hints
            r'->\s*\w+\s*:',              # Return type hints
            r'from\s+typing\s+import'     # Typing imports
        ]
        
        type_hint_count = 0
        for pattern in type_hint_patterns:
            type_hint_count += len(re.findall(pattern, code))
        
        total_functions = len(re.findall(r'def\s+\w+', code))
        total_variables = len(re.findall(r'^\w+\s*=', code, re.MULTILINE))
        
        if total_functions + total_variables == 0:
            return 0.0
            
        # AI tends to add type hints everywhere
        hint_ratio = type_hint_count / (total_functions + total_variables)
        
        if hint_ratio > 0.7:
            return 0.9
        elif hint_ratio > 0.4:
            return 0.7
        elif hint_ratio > 0.1:
            return 0.5
        else:
            return 0.2
    
    def analyze_docstring_completeness(self, code: str) -> float:
        """Analyze completeness of docstrings"""
        try:
            tree = ast.parse(code)
            functions_with_docstrings = 0
            total_functions = 0
            
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    total_functions += 1
                    if (node.body and 
                        isinstance(node.body[0], ast.Expr) and
                        isinstance(node.body[0].value, ast.Constant) and
                        isinstance(node.body[0].value.value, str)):
                        docstring = node.body[0].value.value
                        # Check for comprehensive docstring
                        if any(keyword in docstring.lower() for keyword in ['args:', 'returns:', 'raises:', 'example:']):
                            functions_with_docstrings += 1
            
            if total_functions == 0:
                return 0.0
                
            return functions_with_docstrings / total_functions
        except:
            return 0.0
    
    def analyze(self, code: str) -> Dict[str, float]:
        """Full Python analysis"""
        base_results = super().analyze_code(code)
        
        # Add Python-specific analysis
        python_results = {
            'type_hints_score': self.analyze_type_hints(code),
            'docstring_completeness_score': self.analyze_docstring_completeness(code)
        }
        
        # Combine results
        all_results = {**base_results, **python_results}
        
        # Recalculate composite score with Python-specific metrics
        scores = [
            base_results['composite_score'],
            python_results['type_hints_score'],
            python_results['docstring_completeness_score']
        ]
        
        all_results['composite_score'] = sum(scores) / len(scores)
        
        return all_results