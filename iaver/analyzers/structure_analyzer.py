"""
Analizador de estructura y estilo de código para detectar patrones de IA
"""
import ast
import re
from typing import Dict, List, Tuple
from collections import Counter, defaultdict

class StructureAnalyzer:
    """Analiza patrones estructurales del código que sugieren generación por IA"""
    
    def __init__(self):
        # Patrones típicos de nombres generados por IA
        self.ai_naming_patterns = [
            r'.*_handler$',
            r'.*_processor$',
            r'.*_manager$',
            r'.*_service$',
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
        
        # Palabras típicas en nombres de variables/funciones de IA
        self.ai_name_words = [
            'data', 'info', 'result', 'response', 'request', 'config',
            'setting', 'param', 'arg', 'value', 'item', 'element',
            'handler', 'processor', 'manager', 'service', 'helper',
            'utils', 'utility', 'tool', 'wrapper'
        ]
    
    def extract_ast_info(self, code: str) -> Dict:
        """Extrae información del AST"""
        try:
            tree = ast.parse(code)
            
            info = {
                'functions': [],
                'classes': [],
                'variables': [],
                'imports': [],
                'function_names': [],
                'class_names': [],
                'variable_names': []
            }
            
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    info['functions'].append(node)
                    info['function_names'].append(node.name)
                elif isinstance(node, ast.ClassDef):
                    info['classes'].append(node)
                    info['class_names'].append(node.name)
                elif isinstance(node, ast.Assign):
                    for target in node.targets:
                        if isinstance(target, ast.Name):
                            info['variables'].append(target)
                            info['variable_names'].append(target.id)
                elif isinstance(node, (ast.Import, ast.ImportFrom)):
                    info['imports'].append(node)
            
            return info
        except:
            return {
                'functions': [], 'classes': [], 'variables': [], 'imports': [],
                'function_names': [], 'class_names': [], 'variable_names': []
            }
    
    def analyze_naming_consistency(self, names: List[str]) -> float:
        """Analiza la consistencia en nomenclatura (IA tiende a ser muy consistente)"""
        if len(names) < 3:
            return 0.5  # Insuficientes datos
            
        # Analizar patrones de naming
        snake_case = sum(1 for name in names if '_' in name and name.islower())
        camel_case = sum(1 for name in names if any(c.isupper() for c in name[1:]) and '_' not in name)
        all_lower = sum(1 for name in names if name.islower() and '_' not in name)
        
        total = len(names)
        consistency_scores = [snake_case/total, camel_case/total, all_lower/total]
        max_consistency = max(consistency_scores)
        
        # IA tiende a ser muy consistente (>0.8)
        if max_consistency > 0.9:
            return 0.9
        elif max_consistency > 0.8:
            return 0.7
        else:
            return 0.3
    
    def analyze_naming_patterns(self, names: List[str]) -> float:
        """Analiza si los nombres siguen patrones típicos de IA"""
        if not names:
            return 0.0
            
        ai_pattern_matches = 0
        
        for name in names:
            for pattern in self.ai_naming_patterns:
                if re.match(pattern, name, re.IGNORECASE):
                    ai_pattern_matches += 1
                    break
        
        return ai_pattern_matches / len(names)
    
    def analyze_name_verbosity(self, names: List[str]) -> float:
        """Analiza si los nombres son excesivamente descriptivos (típico de IA)"""
        if not names:
            return 0.0
            
        # Contar palabras en nombres (separadas por _ o camelCase)
        total_words = 0
        total_names = len(names)
        
        for name in names:
            # Separar por underscore
            parts = name.split('_')
            words_in_name = len(parts)
            
            # También considerar camelCase
            camel_words = len(re.findall(r'[A-Z][a-z]*|[a-z]+', name))
            words_in_name = max(words_in_name, camel_words)
            
            total_words += words_in_name
        
        avg_words = total_words / total_names if total_names > 0 else 0
        
        # IA tiende a usar nombres de 2-4 palabras
        if 2 <= avg_words <= 4:
            return 0.7
        elif avg_words > 4:
            return 0.9
        else:
            return 0.3
    
    def analyze_function_complexity(self, functions: List[ast.FunctionDef]) -> float:
        """Analiza complejidad de funciones (IA tiende a generar funciones simples pero verbosas)"""
        if not functions:
            return 0.0
            
        complexities = []
        
        for func in functions:
            # Contar líneas de código (aproximado)
            lines = len([node for node in ast.walk(func) if isinstance(node, ast.stmt)])
            
            # Contar estructuras de control
            control_structures = len([
                node for node in ast.walk(func) 
                if isinstance(node, (ast.If, ast.For, ast.While, ast.Try))
            ])
            
            # Complejidad ciclomática básica
            complexity = control_structures + 1
            complexities.append((lines, complexity))
        
        if not complexities:
            return 0.0
            
        avg_lines = sum(c[0] for c in complexities) / len(complexities)
        avg_complexity = sum(c[1] for c in complexities) / len(complexities)
        
        # IA tiende a generar funciones de 5-20 líneas con complejidad baja (1-3)
        if 5 <= avg_lines <= 20 and avg_complexity <= 3:
            return 0.8
        elif avg_lines > 20 and avg_complexity <= 2:
            return 0.9  # Funciones largas pero simples (muy típico de IA)
        else:
            return 0.4
    
    def analyze_import_patterns(self, imports: List[ast.stmt]) -> float:
        """Analiza patrones de importación típicos de IA"""
        if not imports:
            return 0.0
            
        import_names = []
        
        for imp in imports:
            if isinstance(imp, ast.Import):
                for alias in imp.names:
                    import_names.append(alias.name)
            elif isinstance(imp, ast.ImportFrom):
                if imp.module:
                    import_names.append(imp.module)
        
        # Bibliotecas típicamente sugeridas por IA
        ai_typical_imports = [
            'typing', 'dataclasses', 'pathlib', 'collections',
            'itertools', 'functools', 'json', 'sys', 'os',
            'datetime', 'time', 're', 'math'
        ]
        
        ai_imports = sum(1 for imp in import_names if any(ai_lib in imp for ai_lib in ai_typical_imports))
        
        if len(import_names) == 0:
            return 0.0
            
        return ai_imports / len(import_names)
    
    def analyze_code_structure_regularity(self, code: str) -> float:
        """Analiza la regularidad/uniformidad del código (IA tiende a ser muy regular)"""
        lines = [line.strip() for line in code.split('\n') if line.strip()]
        
        if len(lines) < 5:
            return 0.5
            
        # Analizar patrones de indentación
        indentations = []
        for line in lines:
            if line:
                indent = len(line) - len(line.lstrip())
                indentations.append(indent)
        
        # IA tiende a usar indentación muy consistente
        if len(set(indentations)) <= 3:  # Muy pocos niveles de indentación
            return 0.8
        else:
            return 0.4
    
    def analyze(self, code: str) -> Dict[str, float]:
        """Análisis completo de estructura"""
        ast_info = self.extract_ast_info(code)
        
        all_names = (ast_info['function_names'] + 
                    ast_info['class_names'] + 
                    ast_info['variable_names'])
        
        results = {
            'naming_consistency_score': self.analyze_naming_consistency(all_names),
            'naming_patterns_score': self.analyze_naming_patterns(all_names),
            'name_verbosity_score': self.analyze_name_verbosity(all_names),
            'function_complexity_score': self.analyze_function_complexity(ast_info['functions']),
            'import_patterns_score': self.analyze_import_patterns(ast_info['imports']),
            'structure_regularity_score': self.analyze_code_structure_regularity(code),
            'total_functions': len(ast_info['functions']),
            'total_classes': len(ast_info['classes']),
            'total_imports': len(ast_info['imports'])
        }
        
        # Score compuesto
        scores = [
            results['naming_consistency_score'],
            results['naming_patterns_score'],
            results['name_verbosity_score'],
            results['function_complexity_score'],
            results['import_patterns_score'],
            results['structure_regularity_score']
        ]
        
        results['composite_score'] = sum(scores) / len(scores)
        
        return results