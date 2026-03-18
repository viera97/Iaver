"""
Analizador de estilo y formato de código para detectar patrones de IA
"""
import re
import ast
from typing import Dict, List, Tuple
from collections import Counter

class StyleAnalyzer:
    """Analiza patrones de estilo que sugieren generación por IA"""
    
    def __init__(self):
        # Patrones de error handling típicos de IA
        self.ai_error_patterns = [
            r'except\s+Exception\s+as\s+e:',
            r'except\s+.*Error\s+as\s+e:',
            r'try:\s*\n.*\nexcept.*:\s*\n.*pass',
            r'except.*:\s*\n.*print\(',
            r'except.*:\s*\n.*logger\.',
        ]
        
        # Patrones de validación típicos de IA
        self.ai_validation_patterns = [
            r'if.*is None:',
            r'if not.*:',
            r'assert.*is not None',
            r'if len\(.*\) == 0:',
            r'if.*== ""',
            r'raise ValueError\(',
            r'raise TypeError\(',
        ]
    
    def analyze_spacing_consistency(self, code: str) -> float:
        """Analiza consistencia en spacing (IA tiende a ser muy consistente)"""
        lines = code.split('\n')
        
        # Analizar spacing alrededor de operadores
        operator_spacings = []
        
        for line in lines:
            # Buscar operadores y su spacing
            operators = ['=', '==', '!=', '<=', '>=', '<', '>', '+', '-', '*', '/']
            for op in operators:
                if op in line and not line.strip().startswith('#'):
                    # Contar espacios antes y después del operador
                    matches = re.finditer(re.escape(op), line)
                    for match in matches:
                        start, end = match.span()
                        before_space = start > 0 and line[start-1] == ' '
                        after_space = end < len(line) and line[end] == ' '
                        operator_spacings.append((before_space, after_space))
        
        if not operator_spacings:
            return 0.5
            
        # Calcular consistencia
        consistent_spacings = len(set(operator_spacings))
        
        # IA tiende a ser muy consistente (1-2 patrones únicos)
        if consistent_spacings <= 2:
            return 0.9
        elif consistent_spacings <= 3:
            return 0.6
        else:
            return 0.3
    
    def analyze_line_length_distribution(self, code: str) -> float:
        """Analiza distribución de longitud de líneas (IA tiende a ser uniforme)"""
        lines = [line for line in code.split('\n') if line.strip()]
        
        if len(lines) < 5:
            return 0.5
            
        line_lengths = [len(line) for line in lines]
        avg_length = sum(line_lengths) / len(line_lengths)
        
        # Calcular variabilidad
        variance = sum((length - avg_length) ** 2 for length in line_lengths) / len(line_lengths)
        std_dev = variance ** 0.5
        
        # IA tiende a generar líneas de longitud similar
        coefficient_variation = std_dev / avg_length if avg_length > 0 else 0
        
        # Baja variación indica IA
        if coefficient_variation < 0.3:
            return 0.8
        elif coefficient_variation < 0.5:
            return 0.6
        else:
            return 0.3
    
    def analyze_error_handling_patterns(self, code: str) -> float:
        """Analiza patrones de manejo de errores típicos de IA"""
        ai_pattern_matches = 0
        
        for pattern in self.ai_error_patterns:
            matches = re.findall(pattern, code, re.MULTILINE | re.DOTALL)
            ai_pattern_matches += len(matches)
        
        # Contar total de try-except blocks
        try_blocks = len(re.findall(r'try:', code))
        
        if try_blocks == 0:
            return 0.0
            
        # Ratio de patrones de IA vs total de try blocks
        return min(ai_pattern_matches / try_blocks, 1.0)
    
    def analyze_validation_completeness(self, code: str) -> float:
        """Analiza si hay validaciones excesivamente completas (típico de IA)"""
        validation_matches = 0
        
        for pattern in self.ai_validation_patterns:
            matches = re.findall(pattern, code, re.MULTILINE)
            validation_matches += len(matches)
        
        # Contar funciones para tener una medida relativa
        function_count = len(re.findall(r'def\s+\w+', code))
        
        if function_count == 0:
            return 0.0
            
        # IA tiende a agregar muchas validaciones por función
        validations_per_function = validation_matches / function_count
        
        if validations_per_function > 2:
            return 0.9
        elif validations_per_function > 1:
            return 0.7
        else:
            return 0.3
    
    def analyze_string_quote_consistency(self, code: str) -> float:
        """Analiza consistencia en el uso de comillas (IA es muy consistente)"""
        # Contar comillas simples vs dobles
        single_quotes = len(re.findall(r"'[^']*'", code))
        double_quotes = len(re.findall(r'"[^"]*"', code))
        
        total_quotes = single_quotes + double_quotes
        
        if total_quotes < 3:
            return 0.5
            
        # Calcular consistencia
        if total_quotes > 0:
            consistency = max(single_quotes, double_quotes) / total_quotes
        else:
            consistency = 0
            
        # IA tiende a ser muy consistente (>0.9)
        if consistency > 0.95:
            return 0.9
        elif consistency > 0.8:
            return 0.7
        else:
            return 0.3
    
    def analyze_blank_line_patterns(self, code: str) -> float:
        """Analiza patrones de líneas en blanco (IA es muy regular)"""
        lines = code.split('\n')
        
        # Analizar separación entre funciones/clases
        blank_line_sequences = []
        current_blanks = 0
        
        for line in lines:
            if line.strip() == '':
                current_blanks += 1
            else:
                if current_blanks > 0:
                    blank_line_sequences.append(current_blanks)
                current_blanks = 0
        
        if not blank_line_sequences:
            return 0.5
            
        # IA tiende a usar patrones consistentes (1-2 líneas entre funciones)
        unique_patterns = len(set(blank_line_sequences))
        
        if unique_patterns <= 2:
            return 0.8
        elif unique_patterns <= 3:
            return 0.6
        else:
            return 0.3
    
    def analyze_code_organization(self, code: str) -> float:
        """Analiza organización del código (IA tiende a seguir patrones estrictos)"""
        lines = [line.strip() for line in code.split('\n') if line.strip()]
        
        # Detectar orden típico: imports, constantes, clases, funciones, main
        import_lines = [i for i, line in enumerate(lines) if line.startswith(('import ', 'from '))]
        class_lines = [i for i, line in enumerate(lines) if line.startswith('class ')]
        function_lines = [i for i, line in enumerate(lines) if line.startswith('def ')]
        
        organization_score = 0.0
        
        # Verificar si imports están al principio
        if import_lines and all(i < 10 for i in import_lines):
            organization_score += 0.3
            
        # Verificar si clases están antes que funciones
        if class_lines and function_lines:
            if max(class_lines) < min(function_lines):
                organization_score += 0.3
                
        # Verificar si hay main al final
        main_pattern = re.search(r'if\s+__name__\s*==\s*[\'"]__main__[\'"]\s*:', code)
        if main_pattern:
            main_position = code[:main_pattern.start()].count('\n')
            total_lines = len(lines)
            if main_position > total_lines * 0.7:  # En el último 30%
                organization_score += 0.4
        
        return organization_score
    
    def analyze(self, code: str) -> Dict[str, float]:
        """Análisis completo de estilo"""
        results = {
            'spacing_consistency_score': self.analyze_spacing_consistency(code),
            'line_length_distribution_score': self.analyze_line_length_distribution(code),
            'error_handling_score': self.analyze_error_handling_patterns(code),
            'validation_completeness_score': self.analyze_validation_completeness(code),
            'quote_consistency_score': self.analyze_string_quote_consistency(code),
            'blank_line_patterns_score': self.analyze_blank_line_patterns(code),
            'code_organization_score': self.analyze_code_organization(code)
        }
        
        # Score compuesto
        scores = [
            results['spacing_consistency_score'],
            results['line_length_distribution_score'],
            results['error_handling_score'],
            results['validation_completeness_score'],
            results['quote_consistency_score'],
            results['blank_line_patterns_score'],
            results['code_organization_score']
        ]
        
        results['composite_score'] = sum(scores) / len(scores)
        
        return results