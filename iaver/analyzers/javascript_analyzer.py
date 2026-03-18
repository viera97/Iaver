"""
JavaScript/TypeScript-specific analyzer for AI code detection
"""
import re
from typing import Dict, List
from .base_analyzer import BaseAnalyzer

class JavaScriptAnalyzer(BaseAnalyzer):
    """Analyzes JavaScript/TypeScript code for AI-generated patterns"""
    
    def __init__(self):
        super().__init__()
        
        # JavaScript-specific AI patterns
        self.js_ai_patterns = [
            r'function\s+\w+\s*\([^)]*\)\s*\{',
            r'const\s+\w+\s*=\s*\([^)]*\)\s*=>\s*\{',
            r'export\s+(?:default\s+)?(?:function|class|const)',
            r'import\s+.*\s+from\s+[\'"].*[\'"]',
            r'console\.log\s*\(',
            r'document\.getElementById\s*\(',
            r'addEventListener\s*\(',
            r'try\s*\{\s*.*\}\s*catch\s*\(\s*\w+\s*\)'
        ]
        
        # TypeScript-specific patterns
        self.ts_ai_patterns = [
            r'interface\s+\w+\s*\{',
            r'type\s+\w+\s*=',
            r':\s*\w+(?:\[\])?\s*[=;,)]',  # Type annotations
            r'<\w+>',  # Generic types
            r'public\s+\w+\s*\(',
            r'private\s+\w+\s*\(',
            r'export\s+interface'
        ]
    
    def get_language_extensions(self) -> List[str]:
        return ['.js', '.ts', '.jsx', '.tsx']
    
    def extract_comments(self, code: str) -> List[str]:
        """Extract JavaScript/TypeScript comments"""
        comments = []
        
        # Single line comments
        single_line = re.findall(r'//.*$', code, re.MULTILINE)
        comments.extend(single_line)
        
        # Multi-line comments
        multi_line = re.findall(r'/\*.*?\*/', code, re.DOTALL)
        comments.extend(multi_line)
        
        # JSDoc comments
        jsdoc = re.findall(r'/\*\*.*?\*/', code, re.DOTALL)
        comments.extend(jsdoc)
        
        return comments
    
    def extract_function_names(self, code: str) -> List[str]:
        """Extract JavaScript function names"""
        functions = []
        
        # Function declarations
        func_decl = re.findall(r'function\s+(\w+)\s*\(', code)
        functions.extend(func_decl)
        
        # Arrow functions assigned to variables
        arrow_funcs = re.findall(r'(?:const|let|var)\s+(\w+)\s*=\s*\([^)]*\)\s*=>', code)
        functions.extend(arrow_funcs)
        
        # Method definitions in classes/objects
        methods = re.findall(r'(\w+)\s*\([^)]*\)\s*\{', code)
        functions.extend(methods)
        
        # Export functions
        exports = re.findall(r'export\s+(?:default\s+)?function\s+(\w+)', code)
        functions.extend(exports)
        
        return functions
    
    def extract_variable_names(self, code: str) -> List[str]:
        """Extract JavaScript variable names"""
        variables = []
        
        # Variable declarations
        var_patterns = [
            r'(?:const|let|var)\s+(\w+)\s*[=;]',
            r'for\s*\(\s*(?:const|let|var)\s+(\w+)\s+',
            r'catch\s*\(\s*(\w+)\s*\)',
            r'\.then\s*\(\s*(\w+)\s*=>'
        ]
        
        for pattern in var_patterns:
            matches = re.findall(pattern, code)
            variables.extend(matches)
        
        return variables
    
    def get_complexity_indicators(self, code: str) -> Dict[str, int]:
        """Get JavaScript-specific complexity indicators"""
        indicators = {}
        
        # Basic constructs
        indicators['functions'] = len(re.findall(r'function\s+\w+|=>\s*\{', code))
        indicators['classes'] = len(re.findall(r'class\s+\w+', code))
        indicators['imports'] = len(re.findall(r'import\s+.*from', code))
        indicators['exports'] = len(re.findall(r'export\s+', code))
        indicators['try_catch'] = len(re.findall(r'try\s*\{', code))
        indicators['loops'] = len(re.findall(r'(?:for|while)\s*\(', code))
        indicators['conditionals'] = len(re.findall(r'if\s*\(', code))
        
        # ES6+ features
        indicators['arrow_functions'] = len(re.findall(r'=>', code))
        indicators['template_literals'] = len(re.findall(r'`[^`]*`', code))
        indicators['destructuring'] = len(re.findall(r'\{[^}]*\}\s*=', code))
        indicators['async_await'] = len(re.findall(r'(?:async|await)', code))
        
        # TypeScript specific
        indicators['interfaces'] = len(re.findall(r'interface\s+\w+', code))
        indicators['type_annotations'] = len(re.findall(r':\s*\w+', code))
        indicators['generics'] = len(re.findall(r'<[^>]+>', code))
        
        return indicators
    
    def analyze_modern_js_features(self, code: str) -> float:
        """Analyze usage of modern JavaScript features (AI loves ES6+)"""
        modern_features = [
            r'const\s+\w+\s*=',          # const declarations
            r'=>',                       # arrow functions
            r'`[^`]*`',                 # template literals
            r'\{[^}]*\}\s*=',           # destructuring
            r'async\s+function',         # async functions
            r'await\s+\w+',             # await calls
            r'\.map\s*\(',              # array methods
            r'\.filter\s*\(',
            r'\.reduce\s*\(',
            r'\.forEach\s*\(',
            r'import\s+.*from',          # ES6 imports
            r'export\s+(?:default\s+)?'  # ES6 exports
        ]
        
        feature_count = 0
        for pattern in modern_features:
            feature_count += len(re.findall(pattern, code))
        
        # Calculate feature density
        lines = len(code.split('\n'))
        if lines < 5:
            return 0.5
            
        feature_density = feature_count / lines
        
        # AI tends to use lots of modern features
        if feature_density > 0.3:
            return 0.9
        elif feature_density > 0.2:
            return 0.7
        elif feature_density > 0.1:
            return 0.5
        else:
            return 0.2
    
    def analyze_typescript_usage(self, code: str) -> float:
        """Analyze TypeScript-specific patterns"""
        ts_features = 0
        
        for pattern in self.ts_ai_patterns:
            ts_features += len(re.findall(pattern, code))
        
        total_lines = len(code.split('\n'))
        
        if total_lines < 5:
            return 0.0
            
        # TypeScript usage ratio
        ts_ratio = ts_features / total_lines
        
        # AI often generates TypeScript with lots of type annotations
        if ts_ratio > 0.4:
            return 0.9
        elif ts_ratio > 0.2:
            return 0.7
        elif ts_ratio > 0.1:
            return 0.5
        else:
            return 0.0
    
    def analyze_error_handling(self, code: str) -> float:
        """Analyze error handling patterns"""
        try_blocks = len(re.findall(r'try\s*\{', code))
        catch_blocks = len(re.findall(r'catch\s*\(', code))
        promise_catch = len(re.findall(r'\.catch\s*\(', code))
        
        total_functions = len(re.findall(r'function\s+\w+|=>\s*\{', code))
        
        if total_functions == 0:
            return 0.5
            
        error_handling_ratio = (try_blocks + catch_blocks + promise_catch) / total_functions
        
        # AI tends to add comprehensive error handling
        if error_handling_ratio > 0.5:
            return 0.9
        elif error_handling_ratio > 0.3:
            return 0.7
        else:
            return 0.3
    
    def analyze(self, code: str) -> Dict[str, float]:
        """Full JavaScript/TypeScript analysis"""
        base_results = super().analyze_code(code)
        
        # Add JS/TS-specific analysis
        js_results = {
            'modern_features_score': self.analyze_modern_js_features(code),
            'typescript_score': self.analyze_typescript_usage(code),
            'error_handling_score': self.analyze_error_handling(code)
        }
        
        # Combine results
        all_results = {**base_results, **js_results}
        
        # Recalculate composite score with JS/TS-specific metrics
        scores = [
            base_results['composite_score'],
            js_results['modern_features_score'],
            js_results['typescript_score'],
            js_results['error_handling_score']
        ]
        
        all_results['composite_score'] = sum(scores) / len(scores)
        
        return all_results