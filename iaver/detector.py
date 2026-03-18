"""
Multi-language AI code detector
"""
import re
from typing import Dict, List, Tuple, Optional
import os

from .analyzers.base_analyzer import BaseAnalyzer, detect_language
from .analyzers.comment_analyzer import PythonAnalyzer
from .analyzers.java_analyzer import JavaAnalyzer
from .analyzers.javascript_analyzer import JavaScriptAnalyzer
from .analyzers.cpp_analyzer import CppAnalyzer


class FallbackAnalyzer(BaseAnalyzer):
    """Basic fallback analyzer for unsupported languages"""
    
    def extract_comments(self, code: str) -> List[str]:
        """Extract comments using common patterns"""
        comments = []
        # Common comment patterns
        patterns = [
            r'//\s*(.+)',           # C-style line comments
            r'/\*\s*(.*?)\s*\*/',   # C-style block comments  
            r'#\s*(.+)',            # Shell/Python style comments
            r'--\s*(.+)',           # SQL style comments
        ]
        
        for pattern in patterns:
            matches = re.finditer(pattern, code, re.DOTALL | re.MULTILINE)
            comments.extend([match.group(1).strip() for match in matches])
        
        return comments
    
    def extract_function_names(self, code: str) -> List[str]:
        """Extract function names using generic patterns"""
        functions = []
        # Generic function patterns for various languages
        patterns = [
            r'\b(?:function|def|fn|func|sub|procedure)\s+(\w+)',  # Common keywords
            r'\b(\w+)\s*\([^)]*\)\s*\{',  # C-style functions
            r'public\s+\w+\s+(\w+)\s*\([^)]*\)',  # Java-style methods
        ]
        
        for pattern in patterns:
            matches = re.finditer(pattern, code, re.IGNORECASE)
            functions.extend([match.group(1) for match in matches])
        
        return functions
    
    def extract_variable_names(self, code: str) -> List[str]:
        """Extract variable names using generic patterns"""
        variables = []
        # Simple variable declaration patterns
        patterns = [
            r'\b(?:var|let|const|int|string|double|float|char|bool)\s+(\w+)',
            r'\b(\w+)\s*=\s*[^=]',  # Assignment patterns
        ]
        
        for pattern in patterns:
            matches = re.finditer(pattern, code)
            variables.extend([match.group(1) for match in matches if not match.group(1).isupper()])
        
        return variables
    
    def get_complexity_indicators(self, code: str) -> Dict:
        """Get basic complexity indicators"""
        lines = code.split('\n')
        non_empty_lines = [line.strip() for line in lines if line.strip()]
        
        return {
            'total_lines': len(lines),
            'code_lines': len(non_empty_lines), 
            'comment_lines': len([line for line in non_empty_lines if line.startswith(('#', '//', '/*', '--'))]),
            'function_count': len(self.extract_function_names(code)),
            'variable_count': len(self.extract_variable_names(code))
        }
    
    def get_language_extensions(self) -> List[str]:
        """Return empty list as this is a fallback"""
        return []

class MultiLanguageAIDetector:
    """Multi-language detector that coordinates language-specific analyzers"""
    
    def __init__(self):
        # Initialize analyzers for different languages
        self.analyzers = {
            'python': PythonAnalyzer(),
            'java': JavaAnalyzer(),
            'javascript': JavaScriptAnalyzer(),
            'typescript': JavaScriptAnalyzer(),  # Use same analyzer for TypeScript
            'cpp': CppAnalyzer(),
            'c': CppAnalyzer()  # Use same analyzer for C
        }
        
        # Global settings for unsupported languages
        # Use fallback analyzer for basic text analysis  
        self.fallback_analyzer = FallbackAnalyzer()
    
    def get_supported_languages(self) -> List[str]:
        """Get list of supported programming languages"""
        return list(self.analyzers.keys())
    
    def analyze_file(self, file_path: str) -> Dict:
        """Analyze a source code file"""
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                code = f.read()
        except Exception as e:
            return {
                'error': f"Error reading file: {str(e)}",
                'file_path': file_path
            }
        
        return self.analyze_code(code, file_path)
    
    def analyze_code(self, code: str, file_path: str = None) -> Dict:
        """Analyze source code"""
        if not code.strip():
            return {
                'error': "Empty code",
                'file_path': file_path
            }
        
        # Detect language
        language = detect_language(file_path) if file_path else 'unknown'
        
        # Get appropriate analyzer
        analyzer = self.analyzers.get(language)
        if not analyzer:
            # For unsupported languages, use basic text analysis
            return self._analyze_with_fallback(code, file_path, language)
        
        # Perform language-specific analysis
        try:
            analysis_results = analyzer.analyze(code)
        except Exception as e:
            return {
                'error': f"Error during analysis: {str(e)}",
                'file_path': file_path,
                'language': language
            }
        
        # Calculate overall score and risk assessment
        overall_score = analysis_results.get('composite_score', 0.0)
        confidence_level = self._calculate_confidence(overall_score, language)
        risk_category = self._categorize_risk(overall_score)
        
        # Compile complete results
        results = {
            'file_path': file_path,
            'language': language,
            'language_supported': True,
            'overall_score': overall_score,
            'confidence_level': confidence_level,
            'risk_category': risk_category,
            'analysis_details': analysis_results,
            'summary': self._generate_summary(overall_score, analysis_results, language),
            'recommendations': self._generate_recommendations(overall_score, analysis_results, language)
        }
        
        return results
    
    def _analyze_with_fallback(self, code: str, file_path: str, language: str) -> Dict:
        """Fallback analysis for unsupported languages using basic text patterns"""
        # Basic text-based analysis for unsupported languages
        lines = code.split('\n')
        non_empty_lines = [line for line in lines if line.strip()]
        
        # Basic metrics
        total_lines = len(lines)
        code_lines = len(non_empty_lines)
        
        # Count comments (basic patterns)
        comment_patterns = [
            r'//.*$',       # C-style single line
            r'#.*$',        # Python/Shell style
            r'/\*.*?\*/',   # C-style multi line
            r'<!--.*?-->',  # HTML/XML comments
            r'--.*$'        # SQL comments
        ]
        
        comment_lines = 0
        for pattern in comment_patterns:
            import re
            comment_lines += len(re.findall(pattern, code, re.MULTILINE | re.DOTALL))
        
        # Basic AI indicators for any language
        ai_indicators = 0
        
        # Very verbose comments
        if comment_lines > code_lines * 0.3:
            ai_indicators += 1
            
        # Very consistent indentation
        indentations = set()
        for line in non_empty_lines:
            if line:
                indent = len(line) - len(line.lstrip())
                indentations.add(indent)
        
        if len(indentations) <= 3:  # Very consistent
            ai_indicators += 1
        
        # Long variable names (AI tends to be descriptive)
        import re
        var_names = re.findall(r'\b[a-zA-Z_][a-zA-Z0-9_]{5,}\b', code)
        if len(var_names) > code_lines * 0.1:
            ai_indicators += 1
            
        # Calculate basic score
        max_indicators = 3
        basic_score = ai_indicators / max_indicators if max_indicators > 0 else 0.0
        
        # Results for unsupported language
        results = {
            'file_path': file_path,
            'language': language,
            'language_supported': False,
            'overall_score': basic_score,
            'confidence_level': 'Very Low',  # Always low confidence for unsupported languages
            'risk_category': self._categorize_risk(basic_score),
            'analysis_details': {
                'basic_analysis': {
                    'total_lines': total_lines,
                    'code_lines': code_lines,
                    'comment_lines': comment_lines,
                    'ai_indicators_found': ai_indicators,
                    'composite_score': basic_score
                }
            },
            'summary': f"Basic analysis for {language} (limited support)",
            'recommendations': [
                f"Language {language} has limited analysis support",
                "Consider manual review for comprehensive evaluation",
                "Basic text patterns suggest " + ("possible AI generation" if basic_score > 0.5 else "likely human code")
            ]
        }
        
        return results
    
    def _calculate_confidence(self, score: float, language: str) -> str:
        """Calculate confidence level based on score and language support"""
        # Adjust confidence based on language support
        if language in self.analyzers:
            if score > 0.8:
                return "Very High"
            elif score > 0.65:
                return "High"
            elif score > 0.5:
                return "Medium"
            elif score > 0.35:
                return "Low"
            else:
                return "Very Low"
        else:
            # Lower confidence for unsupported languages
            return "Very Low"
    
    def _categorize_risk(self, score: float) -> str:
        """Categorize risk level based on score"""
        if score > 0.75:
            return "High Risk - Likely AI Generated"
        elif score > 0.6:
            return "Medium-High Risk - Probably AI Generated"
        elif score > 0.45:
            return "Medium Risk - Possibly AI Generated"
        elif score > 0.3:
            return "Low-Medium Risk - Unlikely AI Generated"
        else:
            return "Low Risk - Likely Human Written"
    
    def _generate_summary(self, overall_score: float, analysis: Dict, language: str) -> str:
        """Generate analysis summary"""
        summary_parts = []
        
        # Overall assessment
        summary_parts.append(f"Language: {language.capitalize()}")
        summary_parts.append(f"Overall AI likelihood: {overall_score:.3f} ({self._categorize_risk(overall_score)})")
        
        # Language-specific findings
        if language in self.analyzers:
            # Add language-specific insights
            if 'comment_patterns_score' in analysis and analysis['comment_patterns_score'] > 0.7:
                summary_parts.append("• Comments show strong AI patterns")
            if 'naming_consistency_score' in analysis and analysis['naming_consistency_score'] > 0.8:
                summary_parts.append("• Very consistent naming patterns detected")
            if 'type_hints_score' in analysis and analysis['type_hints_score'] > 0.7:
                summary_parts.append("• Extensive type annotations (Python)")
            if 'modern_features_score' in analysis and analysis['modern_features_score'] > 0.7:
                summary_parts.append("• Heavy use of modern language features")
        else:
            summary_parts.append("• Limited analysis available for this language")
        
        return "\n".join(summary_parts)
    
    def _generate_recommendations(self, overall_score: float, analysis: Dict, language: str) -> List[str]:
        """Generate recommendations based on analysis"""
        recommendations = []
        
        if overall_score > 0.6:
            recommendations.append("Consider manual review - high probability of AI generation")
            recommendations.append("Ask student to explain code logic and design decisions")
            
        if language not in self.analyzers:
            recommendations.append(f"Language {language} has limited automated analysis support")
            recommendations.append("Manual code review recommended for comprehensive evaluation")
        else:
            # Language-specific recommendations
            if 'comment_patterns_score' in analysis and analysis['comment_patterns_score'] > 0.7:
                recommendations.append("Comments are unusually structured - investigate further")
                
            if 'naming_consistency_score' in analysis and analysis['naming_consistency_score'] > 0.8:
                recommendations.append("Naming patterns are very consistent - typical of AI")
            
        if overall_score < 0.3:
            recommendations.append("Code appears to be human-written")
        
        return recommendations
    
    def analyze_directory(self, directory_path: str, extensions: List[str] = None) -> List[Dict]:
        """Analyze all supported files in a directory"""
        results = []
        
        # Default extensions if none provided
        if extensions is None:
            extensions = ['.py', '.java', '.js', '.ts', '.cpp', '.c', '.h', '.hpp', 
                         '.cc', '.cxx', '.jsx', '.tsx']
        
        for root, dirs, files in os.walk(directory_path):
            for file in files:
                file_ext = os.path.splitext(file)[1].lower()
                if file_ext in extensions:
                    file_path = os.path.join(root, file)
                    try:
                        result = self.analyze_file(file_path)
                        results.append(result)
                    except Exception as e:
                        results.append({
                            'file_path': file_path,
                            'error': str(e)
                        })
        
        return results
    
    def analyze_multiple_files(self, file_paths: List[str]) -> List[Dict]:
        """Analyze multiple files"""
        results = []
        
        for file_path in file_paths:
            try:
                result = self.analyze_file(file_path) 
                results.append(result)
            except Exception as e:
                results.append({
                    'file_path': file_path,
                    'error': str(e)
                })
        
        return results

# Backward compatibility - alias the old class name  
AICodeDetector = MultiLanguageAIDetector