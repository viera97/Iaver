"""
Base analyzer for multi-language AI code detection
"""
import re
from typing import Dict, List, Tuple, Optional
from abc import ABC, abstractmethod
import os

class BaseAnalyzer(ABC):
    """Base class for language-specific analyzers"""
    
    def __init__(self):
        # Common AI patterns across languages
        self.ai_comment_keywords = [
            'initialize', 'instantiate', 'implement', 'functionality',
            'parameter', 'argument', 'validate', 'ensure', 'handle',
            'appropriate', 'necessary', 'required', 'optimal',
            'efficient', 'robust', 'comprehensive', 'sophisticated',
            'example', 'returns', 'throws', 'exception'
        ]
        
        # Naming patterns typical of AI-generated code
        self.ai_naming_patterns = [
            r'.*_handler$',
            r'.*_processor$', 
            r'.*_manager$',
            r'.*_service$',
            r'.*_helper$',
            r'.*_utility$',
            r'^handle_.*',
            r'^process_.*',
            r'^initialize_.*',
            r'^setup_.*',
            r'^create_.*',
            r'^get_.*_data$',
            r'^validate_.*',
            r'.*_config$',
            r'.*_settings$'
        ]
    
    @abstractmethod
    def get_language_extensions(self) -> List[str]:
        """Return file extensions for this language"""
        pass
    
    @abstractmethod
    def extract_comments(self, code: str) -> List[str]:
        """Extract comments from code"""
        pass
    
    @abstractmethod
    def extract_function_names(self, code: str) -> List[str]:
        """Extract function/method names"""
        pass
        
    @abstractmethod
    def extract_variable_names(self, code: str) -> List[str]:
        """Extract variable names"""
        pass
    
    @abstractmethod
    def get_complexity_indicators(self, code: str) -> Dict[str, int]:
        """Get language-specific complexity indicators"""
        pass
    
    def analyze_comment_patterns(self, comments: List[str]) -> float:
        """Analyze AI patterns in comments - common across languages"""
        if not comments:
            return 0.0
            
        ai_keyword_count = 0
        total_words = 0
        
        for comment in comments:
            # Remove comment symbols and clean
            clean_comment = re.sub(r'[/*#]+', ' ', comment.lower())
            words = re.findall(r'\w+', clean_comment)
            total_words += len(words)
            
            # Count AI keywords
            ai_keywords_in_comment = sum(1 for word in words if word in self.ai_comment_keywords)
            ai_keyword_count += ai_keywords_in_comment
        
        if total_words == 0:
            return 0.0
            
        ai_ratio = ai_keyword_count / total_words
        return min(ai_ratio * 4, 1.0)  # Scale to 0-1
    
    def analyze_naming_consistency(self, names: List[str]) -> float:
        """Analyze naming consistency across languages"""
        if len(names) < 3:
            return 0.5
            
        # Analyze different naming conventions
        snake_case = sum(1 for name in names if '_' in name and name.islower())
        camel_case = sum(1 for name in names if any(c.isupper() for c in name[1:]) and '_' not in name)
        pascal_case = sum(1 for name in names if name and name[0].isupper())
        all_caps = sum(1 for name in names if name.isupper())
        
        total = len(names)
        consistency_scores = [snake_case/total, camel_case/total, pascal_case/total, all_caps/total]
        max_consistency = max(consistency_scores)
        
        # AI tends to be very consistent (>0.8)
        if max_consistency > 0.9:
            return 0.9
        elif max_consistency > 0.8:
            return 0.7
        else:
            return 0.3
    
    def analyze_naming_patterns(self, names: List[str]) -> float:
        """Analyze if names follow AI-typical patterns"""
        if not names:
            return 0.0
            
        ai_pattern_matches = 0
        
        for name in names:
            for pattern in self.ai_naming_patterns:
                if re.match(pattern, name, re.IGNORECASE):
                    ai_pattern_matches += 1
                    break
        
        return ai_pattern_matches / len(names)
    
    def analyze_comment_verbosity(self, comments: List[str]) -> float:
        """Analyze if comments are overly verbose (typical of AI)"""
        if not comments:
            return 0.0
            
        total_words = 0
        for comment in comments:
            clean_comment = re.sub(r'[/*#]+', ' ', comment)
            words = len(re.findall(r'\w+', clean_comment))
            total_words += words
        
        avg_length = total_words / len(comments)
        
        # AI tends to generate comments of 5-15 words
        if 5 <= avg_length <= 15:
            return 0.7
        elif avg_length > 15:
            return 0.9
        else:
            return 0.3
    
    def analyze_code(self, code: str) -> Dict[str, float]:
        """Main analysis method - to be called by language-specific analyzers"""
        comments = self.extract_comments(code)
        function_names = self.extract_function_names(code)
        variable_names = self.extract_variable_names(code)
        complexity = self.get_complexity_indicators(code)
        
        all_names = function_names + variable_names
        
        results = {
            'comment_patterns_score': self.analyze_comment_patterns(comments),
            'comment_verbosity_score': self.analyze_comment_verbosity(comments),
            'naming_consistency_score': self.analyze_naming_consistency(all_names),
            'naming_patterns_score': self.analyze_naming_patterns(all_names),
            'complexity_analysis': complexity,
            'total_comments': len(comments),
            'total_functions': len(function_names),
            'total_variables': len(variable_names)
        }
        
        # Composite score
        scores = [
            results['comment_patterns_score'],
            results['comment_verbosity_score'],
            results['naming_consistency_score'],
            results['naming_patterns_score']
        ]
        
        results['composite_score'] = sum(scores) / len(scores)
        
        return results

def detect_language(file_path: str) -> str:
    """Detect programming language from file extension"""
    ext = os.path.splitext(file_path)[1].lower()
    
    language_map = {
        '.py': 'python',
        '.java': 'java', 
        '.js': 'javascript',
        '.ts': 'typescript',
        '.cpp': 'cpp',
        '.cc': 'cpp',
        '.cxx': 'cpp',
        '.c': 'c',
        '.h': 'c',
        '.hpp': 'cpp',
        '.cs': 'csharp',
        '.rb': 'ruby',
        '.php': 'php',
        '.go': 'go',
        '.rs': 'rust',
        '.kt': 'kotlin',
        '.swift': 'swift'
    }
    
    return language_map.get(ext, 'unknown')