"""
Java-specific analyzer for AI code detection
"""
import re
from typing import Dict, List
from .base_analyzer import BaseAnalyzer

class JavaAnalyzer(BaseAnalyzer):
    """Analyzes Java code for AI-generated patterns"""
    
    def __init__(self):
        super().__init__()
        
        # Java-specific AI patterns
        self.java_ai_patterns = [
            r'public\s+static\s+void\s+main\s*\(\s*String\[\]\s+\w+\s*\)',
            r'System\.out\.println\s*\(',
            r'Scanner\s+\w+\s*=\s*new\s+Scanner\s*\(\s*System\.in\s*\)',
            r'public\s+class\s+\w+\s*\{',
            r'private\s+static\s+final\s+',
            r'@Override',
            r'throw\s+new\s+\w+Exception\s*\(',
            r'try\s*\{\s*.*\}\s*catch\s*\(\s*\w+\s+\w+\s*\)'
        ]
        
        # Typical Java AI variable names
        self.java_ai_names = [
            'scanner', 'input', 'userInput', 'inputValue', 'result', 
            'output', 'data', 'value', 'number', 'text', 'string',
            'list', 'array', 'map', 'set', 'collection'
        ]
    
    def get_language_extensions(self) -> List[str]:
        return ['.java']
    
    def extract_comments(self, code: str) -> List[str]:
        """Extract Java comments (// and /* */)"""
        comments = []
        
        # Single line comments
        single_line = re.findall(r'//.*$', code, re.MULTILINE)
        comments.extend(single_line)
        
        # Multi-line comments
        multi_line = re.findall(r'/\*.*?\*/', code, re.DOTALL)
        comments.extend(multi_line)
        
        # Javadoc comments
        javadoc = re.findall(r'/\*\*.*?\*/', code, re.DOTALL)
        comments.extend(javadoc)
        
        return comments
    
    def extract_function_names(self, code: str) -> List[str]:
        """Extract Java method names"""
        # Method declarations
        methods = re.findall(r'(?:public|private|protected|static|\s)*\w+\s+(\w+)\s*\([^)]*\)\s*(?:throws\s+\w+)?\s*[{;]', code)
        
        # Constructor names (same as class name)
        constructors = re.findall(r'public\s+(\w+)\s*\([^)]*\)\s*\{', code)
        
        return methods + constructors
    
    def extract_variable_names(self, code: str) -> List[str]:
        """Extract Java variable names"""
        variables = []
        
        # Variable declarations
        var_patterns = [
            r'(?:public|private|protected|static|final|\s)*\w+\s+(\w+)\s*(?:=|;)',
            r'for\s*\(\s*\w+\s+(\w+)\s*[:=]',
            r'catch\s*\(\s*\w+\s+(\w+)\s*\)'
        ]
        
        for pattern in var_patterns:
            matches = re.findall(pattern, code)
            variables.extend(matches)
        
        return variables
    
    def get_complexity_indicators(self, code: str) -> Dict[str, int]:
        """Get Java-specific complexity indicators"""
        indicators = {}
        
        # Count different Java constructs
        indicators['classes'] = len(re.findall(r'class\s+\w+', code))
        indicators['interfaces'] = len(re.findall(r'interface\s+\w+', code))
        indicators['methods'] = len(re.findall(r'(?:public|private|protected)\s+(?:static\s+)?\w+\s+\w+\s*\(', code))
        indicators['try_catch'] = len(re.findall(r'try\s*\{', code))
        indicators['loops'] = len(re.findall(r'(?:for|while)\s*\(', code)) 
        indicators['conditionals'] = len(re.findall(r'if\s*\(', code))
        indicators['imports'] = len(re.findall(r'import\s+', code))
        indicators['annotations'] = len(re.findall(r'@\w+', code))
        
        return indicators
    
    def analyze_java_specific_patterns(self, code: str) -> float:
        """Analyze Java-specific AI patterns"""
        pattern_matches = 0
        
        for pattern in self.java_ai_patterns:
            matches = re.findall(pattern, code, re.MULTILINE | re.DOTALL)
            pattern_matches += len(matches)
        
        # Normalize by code length
        lines = len(code.split('\n'))
        if lines < 10:
            return 0.5
            
        pattern_density = pattern_matches / (lines / 10)
        return min(pattern_density, 1.0)
    
    def analyze_exception_handling(self, code: str) -> float:
        """Analyze exception handling patterns (AI tends to be very thorough)"""
        try_blocks = len(re.findall(r'try\s*\{', code))
        catch_blocks = len(re.findall(r'catch\s*\(', code))
        throw_statements = len(re.findall(r'throw\s+new', code))
        
        total_statements = len(re.findall(r'[;}]', code))
        
        if total_statements < 5:
            return 0.5
            
        exception_ratio = (try_blocks + catch_blocks + throw_statements) / total_statements
        
        # AI tends to add lots of exception handling
        if exception_ratio > 0.2:
            return 0.9
        elif exception_ratio > 0.1:
            return 0.7
        else:
            return 0.3
    
    def analyze(self, code: str) -> Dict[str, float]:
        """Full Java analysis"""
        base_results = super().analyze_code(code)
        
        # Add Java-specific analysis
        java_results = {
            'java_patterns_score': self.analyze_java_specific_patterns(code),
            'exception_handling_score': self.analyze_exception_handling(code)
        }
        
        # Combine results
        all_results = {**base_results, **java_results}
        
        # Recalculate composite score with Java-specific metrics
        scores = [
            base_results['composite_score'],
            java_results['java_patterns_score'],
            java_results['exception_handling_score']
        ]
        
        all_results['composite_score'] = sum(scores) / len(scores)
        
        return all_results