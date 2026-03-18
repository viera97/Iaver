"""
C/C++-specific analyzer for AI code detection
"""
import re
from typing import Dict, List
from .base_analyzer import BaseAnalyzer

class CppAnalyzer(BaseAnalyzer):
    """Analyzes C/C++ code for AI-generated patterns"""
    
    def __init__(self):
        super().__init__()
        
        # C/C++-specific AI patterns
        self.cpp_ai_patterns = [
            r'#include\s*<[^>]+>',
            r'using\s+namespace\s+std\s*;',
            r'int\s+main\s*\(\s*(?:int\s+argc\s*,\s*char\s*\*\s*argv\[\])?\s*\)',
            r'std::\w+',
            r'cout\s*<<',
            r'cin\s*>>',
            r'endl',
            r'try\s*\{\s*.*\}\s*catch\s*\(\s*.*\s*\)',
            r'throw\s+\w+',
            r'class\s+\w+\s*\{',
            r'public\s*:',
            r'private\s*:',
            r'protected\s*:'
        ]
        
        # Memory management patterns (AI often over-engineers)
        self.memory_patterns = [
            r'new\s+\w+',
            r'delete\s+\w+',
            r'malloc\s*\(',
            r'free\s*\(',
            r'unique_ptr',
            r'shared_ptr',
            r'weak_ptr'
        ]
    
    def get_language_extensions(self) -> List[str]:
        return ['.c', '.cpp', '.cc', '.cxx', '.h', '.hpp']
    
    def extract_comments(self, code: str) -> List[str]:
        """Extract C/C++ comments"""
        comments = []
        
        # Single line comments
        single_line = re.findall(r'//.*$', code, re.MULTILINE)
        comments.extend(single_line)
        
        # Multi-line comments
        multi_line = re.findall(r'/\*.*?\*/', code, re.DOTALL)
        comments.extend(multi_line)
        
        return comments
    
    def extract_function_names(self, code: str) -> List[str]:
        """Extract C/C++ function names"""
        functions = []
        
        # Function definitions
        func_patterns = [
            r'\w+\s+(\w+)\s*\([^)]*\)\s*\{',  # Return_type function_name(params) {
            r'(\w+)\s*\([^)]*\)\s*\{',        # function_name(params) {
        ]
        
        for pattern in func_patterns:
            matches = re.findall(pattern, code)
            functions.extend(matches)
        
        # Remove common keywords that might be matched
        keywords = ['if', 'for', 'while', 'switch', 'return', 'int', 'float', 'double', 'char']
        functions = [f for f in functions if f not in keywords]
        
        return functions
    
    def extract_variable_names(self, code: str) -> List[str]:
        """Extract C/C++ variable names"""
        variables = []
        
        # Variable declarations
        var_patterns = [
            r'(?:int|float|double|char|string|bool|auto)\s+(\w+)\s*[=;]',
            r'for\s*\(\s*(?:int|auto)\s+(\w+)\s*[=:]',
            r'catch\s*\(\s*\w+\s*&?\s*(\w+)\s*\)'
        ]
        
        for pattern in var_patterns:
            matches = re.findall(pattern, code)
            variables.extend(matches)
        
        return variables
    
    def get_complexity_indicators(self, code: str) -> Dict[str, int]:
        """Get C/C++-specific complexity indicators"""
        indicators = {}
        
        # Basic constructs
        indicators['functions'] = len(re.findall(r'\w+\s+\w+\s*\([^)]*\)\s*\{', code))
        indicators['classes'] = len(re.findall(r'class\s+\w+', code))
        indicators['structs'] = len(re.findall(r'struct\s+\w+', code))
        indicators['includes'] = len(re.findall(r'#include', code))
        indicators['loops'] = len(re.findall(r'(?:for|while)\s*\(', code))
        indicators['conditionals'] = len(re.findall(r'if\s*\(', code))
        indicators['switches'] = len(re.findall(r'switch\s*\(', code))
        
        # C++ specific features
        indicators['namespaces'] = len(re.findall(r'namespace\s+\w+', code))
        indicators['templates'] = len(re.findall(r'template\s*<', code))
        indicators['inheritance'] = len(re.findall(r':\s*(?:public|private|protected)', code))
        indicators['operator_overload'] = len(re.findall(r'operator\s*[+\-*/%=<>!]', code))
        
        # Memory management
        indicators['dynamic_allocation'] = len(re.findall(r'(?:new|delete|malloc|free)', code))
        indicators['smart_pointers'] = len(re.findall(r'(?:unique_ptr|shared_ptr|weak_ptr)', code))
        
        return indicators
    
    def analyze_cpp_features(self, code: str) -> float:
        """Analyze modern C++ feature usage (AI loves modern C++)"""
        modern_features = [
            r'auto\s+\w+',              # Auto type deduction
            r'std::\w+',                # Standard library usage
            r'using\s+namespace',       # Namespace usage
            r'template\s*<',            # Templates
            r'std::vector',             # STL containers
            r'std::map',
            r'std::string',
            r'std::unique_ptr',         # Smart pointers
            r'std::shared_ptr',
            r'lambda\s*\[',             # Lambda functions
            r'->\s*\w+',                # Member access operator
            r'::\w+',                   # Scope resolution
        ]
        
        feature_count = 0
        for pattern in modern_features:
            feature_count += len(re.findall(pattern, code))
        
        lines = len(code.split('\n'))
        if lines < 5:
            return 0.5
            
        feature_density = feature_count / lines
        
        # AI tends to use lots of modern C++ features
        if feature_density > 0.4:
            return 0.9
        elif feature_density > 0.2:
            return 0.7
        elif feature_density > 0.1:
            return 0.5
        else:
            return 0.2
    
    def analyze_memory_management(self, code: str) -> float:
        """Analyze memory management patterns (AI tends to be overly cautious)"""
        raw_pointers = len(re.findall(r'\*\s*\w+', code))
        smart_pointers = len(re.findall(r'(?:unique_ptr|shared_ptr|weak_ptr)', code))
        new_delete = len(re.findall(r'(?:new|delete)', code))
        malloc_free = len(re.findall(r'(?:malloc|free)', code))
        
        total_memory_ops = raw_pointers + smart_pointers + new_delete + malloc_free
        
        if total_memory_ops == 0:
            return 0.5
            
        # AI prefers smart pointers over raw memory management
        smart_pointer_ratio = smart_pointers / total_memory_ops
        
        if smart_pointer_ratio > 0.7:
            return 0.9  # Very likely AI (prefers safe memory management)
        elif smart_pointer_ratio > 0.4:
            return 0.7
        elif smart_pointer_ratio > 0.1:
            return 0.5
        else:
            return 0.2
    
    def analyze_error_handling(self, code: str) -> float:
        """Analyze error handling patterns"""
        try_blocks = len(re.findall(r'try\s*\{', code))
        catch_blocks = len(re.findall(r'catch\s*\(', code))
        throw_statements = len(re.findall(r'throw\s+\w+', code))
        
        total_functions = len(re.findall(r'\w+\s*\([^)]*\)\s*\{', code))
        
        if total_functions == 0:
            return 0.5
            
        exception_ratio = (try_blocks + catch_blocks + throw_statements) / total_functions
        
        # AI tends to add comprehensive exception handling
        if exception_ratio > 0.3:
            return 0.9
        elif exception_ratio > 0.2:
            return 0.7
        else:
            return 0.3
    
    def analyze(self, code: str) -> Dict[str, float]:
        """Full C/C++ analysis"""
        base_results = super().analyze_code(code)
        
        # Add C++-specific analysis
        cpp_results = {
            'cpp_features_score': self.analyze_cpp_features(code),
            'memory_management_score': self.analyze_memory_management(code),
            'error_handling_score': self.analyze_error_handling(code)
        }
        
        # Combine results
        all_results = {**base_results, **cpp_results}
        
        # Recalculate composite score with C++-specific metrics
        scores = [
            base_results['composite_score'],
            cpp_results['cpp_features_score'],
            cpp_results['memory_management_score'],
            cpp_results['error_handling_score']
        ]
        
        all_results['composite_score'] = sum(scores) / len(scores)
        
        return all_results