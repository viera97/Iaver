"""
Generador de reportes para análisis de código IA
"""
import json
from datetime import datetime
from typing import List, Dict
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.progress import Progress, BarColumn, TextColumn
import os

class ReportGenerator:
    """Genera reportes en diferentes formatos"""
    
    def __init__(self):
        self.console = Console()
    
    def generate_console_report(self, results: List[Dict]) -> None:
        """Genera reporte en consola con colores y formato"""
        self.console.print("\n[bold blue]🔍 IAVER - AI Code Detection Report[/bold blue]")
        self.console.print(f"[dim]Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}[/dim]\n")
        
        if not results:
            self.console.print("[red]No files analyzed[/red]")
            return
        
        # Summary table
        self._print_summary_table(results)
        
        # Detailed results por archivo
        for result in results:
            if 'error' not in result:
                self._print_file_detail(result)
        
        # Final recommendations
        self._print_final_recommendations(results)
    
    def _print_summary_table(self, results: List[Dict]) -> None:
        """Imprime tabla resumen"""
        table = Table(title="📊 Analysis Summary")
        table.add_column("File", style="cyan")
        table.add_column("AI Score", justify="center")
        table.add_column("Risk Level", justify="center")
        table.add_column("Confidence", justify="center")
        
        for result in results:
            if 'error' in result:
                table.add_row(
                    os.path.basename(result['file_path']),
                    "[red]Error[/red]",
                    "[red]N/A[/red]",
                    "[red]N/A[/red]"
                )
            else:
                score = result['overall_score']
                risk_color = self._get_risk_color(score)
                confidence_color = self._get_confidence_color(result['confidence_level'])
                
                table.add_row(
                    os.path.basename(result['file_path']),
                    f"{score:.3f}",
                    f"[{risk_color}]{result['risk_category']}[/{risk_color}]",
                    f"[{confidence_color}]{result['confidence_level']}[/{confidence_color}]"
                )
        
        self.console.print(table)
        self.console.print()
    
    def _print_file_detail(self, result: Dict) -> None:
        """Imprime detalles de análisis para un archivo"""
        file_name = os.path.basename(result['file_path']) if result.get('file_path') else 'Direct Input'
        score = result['overall_score']
        language = result.get('language', 'unknown').capitalize()
        language_supported = result.get('language_supported', True)
        
        # Panel principal
        title = f"📄 {file_name}"
        risk_color = self._get_risk_color(score)
        
        content = []
        content.append(f"[bold]Language:[/bold] {language}")
        if not language_supported:
            content.append("[yellow]⚠️  Limited language support[/yellow]")
        content.append(f"[bold]Overall AI Score:[/bold] {score:.3f}")
        content.append(f"[bold]Risk Category:[/bold] [{risk_color}]{result['risk_category']}[/{risk_color}]")
        content.append(f"[bold]Confidence:[/bold] {result['confidence_level']}")
        content.append("")
        
        # Detailed scores - handle different analysis structures
        analysis = result['analysis_details']
        content.append("[bold]📋 Detailed Analysis:[/bold]")
        
        if language_supported and language.lower() in ['python', 'java', 'javascript', 'typescript', 'cpp', 'c']:
            # Language-specific detailed analysis
            base_score = analysis.get('composite_score', 0)
            content.append(f"  • Base Analysis Score: {base_score:.3f}")
            
            # Show language-specific metrics
            if 'type_hints_score' in analysis:
                content.append(f"  • Type Hints Usage: {analysis['type_hints_score']:.3f}")
            if 'java_patterns_score' in analysis:
                content.append(f"  • Java Patterns: {analysis['java_patterns_score']:.3f}")
            if 'modern_features_score' in analysis:
                content.append(f"  • Modern Features: {analysis['modern_features_score']:.3f}")
            if 'cpp_features_score' in analysis:
                content.append(f"  • C++ Features: {analysis['cpp_features_score']:.3f}")
            if 'exception_handling_score' in analysis:
                content.append(f"  • Exception Handling: {analysis['exception_handling_score']:.3f}")
            if 'error_handling_score' in analysis:
                content.append(f"  • Error Handling: {analysis['error_handling_score']:.3f}")
            if 'memory_management_score' in analysis:
                content.append(f"  • Memory Management: {analysis['memory_management_score']:.3f}")
        else:
            # Basic analysis for unsupported languages
            if 'basic_analysis' in analysis:
                basic = analysis['basic_analysis']
                content.append(f"  • Code Lines: {basic.get('code_lines', 0)}")
                content.append(f"  • Comment Lines: {basic.get('comment_lines', 0)}")
                content.append(f"  • AI Indicators: {basic.get('ai_indicators_found', 0)}")
        
        content.append("")
        
        # Key findings
        content.append("[bold]🔍 Key Findings:[/bold]")
        findings = self._extract_key_findings(analysis, language_supported)
        if findings:
            for finding in findings:
                content.append(f"  • {finding}")
        else:
            content.append("  • No significant patterns detected")
        
        if result.get('recommendations'):
            content.append("")
            content.append("[bold]💡 Recommendations:[/bold]")
            for rec in result['recommendations']:
                content.append(f"  • {rec}")
        
        panel = Panel(
            "\n".join(content),
            title=title,
            border_style=risk_color
        )
        
        self.console.print(panel)
        self.console.print()
    
    def _extract_key_findings(self, analysis: Dict, language_supported: bool) -> List[str]:
        """Extrae hallazgos clave del análisis"""
        findings = []
        
        if not language_supported:
            # Basic findings for unsupported languages
            if 'basic_analysis' in analysis:
                basic = analysis['basic_analysis']
                if basic.get('ai_indicators_found', 0) > 1:
                    findings.append("Multiple AI indicators detected in text analysis")
                if basic.get('comment_lines', 0) > basic.get('code_lines', 1) * 0.3:
                    findings.append("High comment-to-code ratio")
            return findings
        
        # Language-specific findings
        if 'comment_patterns_score' in analysis and analysis['comment_patterns_score'] > 0.7:
            findings.append("High AI-pattern comments detected")
        if 'comment_verbosity_score' in analysis and analysis['comment_verbosity_score'] > 0.7:
            findings.append("Comments are unusually verbose") 
        if 'naming_consistency_score' in analysis and analysis['naming_consistency_score'] > 0.8:
            findings.append("Very consistent naming patterns")
        if 'naming_patterns_score' in analysis and analysis['naming_patterns_score'] > 0.7:
            findings.append("AI-typical naming patterns detected")
        
        # Language-specific patterns
        if 'type_hints_score' in analysis and analysis['type_hints_score'] > 0.7:
            findings.append("Extensive type annotations (Python)")
        if 'docstring_completeness_score' in analysis and analysis['docstring_completeness_score'] > 0.7:
            findings.append("Very complete docstrings (typical of AI)")
        if 'java_patterns_score' in analysis and analysis['java_patterns_score'] > 0.7:
            findings.append("Strong Java AI patterns detected")
        if 'modern_features_score' in analysis and analysis['modern_features_score'] > 0.7:
            findings.append("Heavy use of modern language features")
        if 'typescript_score' in analysis and analysis['typescript_score'] > 0.7:
            findings.append("Extensive TypeScript annotations")
        if 'cpp_features_score' in analysis and analysis['cpp_features_score'] > 0.7:
            findings.append("Modern C++ patterns detected")
        if 'memory_management_score' in analysis and analysis['memory_management_score'] > 0.7:
            findings.append("Sophisticated memory management (C++)")
        if any(analysis.get(key, 0) > 0.7 for key in analysis.keys() 
               if key.endswith('_handling_score')):
            findings.append("Comprehensive error handling patterns")
        
        return findings
    
    def _get_risk_color(self, score: float) -> str:
        """Retorna color basado en risk score"""
        if score > 0.75:
            return "red"
        elif score > 0.6:
            return "yellow"
        elif score > 0.45:
            return "blue"
        else:
            return "green"
    
    def _get_confidence_color(self, confidence: str) -> str:
        """Retorna color basado en confidence level"""
        if confidence in ["Very High", "High"]:
            return "green"
        elif confidence == "Medium":
            return "yellow"
        else:
            return "red"
    
    def _print_final_recommendations(self, results: List[Dict]) -> None:
        """Imprime recomendaciones finales"""
        successful_results = [r for r in results if 'error' not in r]
        
        if not successful_results:
            return
        
        # Calcular estadísticas generales
        high_risk_count = sum(1 for r in successful_results if r['overall_score'] > 0.6)
        medium_risk_count = sum(1 for r in successful_results if 0.3 < r['overall_score'] <= 0.6)
        low_risk_count = sum(1 for r in successful_results if r['overall_score'] <= 0.3)
        
        content = []
        content.append(f"[bold]📊 Summary Statistics:[/bold]")
        content.append(f"  • Total files analyzed: {len(successful_results)}")
        content.append(f"  • High risk files: [red]{high_risk_count}[/red]")
        content.append(f"  • Medium risk files: [yellow]{medium_risk_count}[/yellow]")
        content.append(f"  • Low risk files: [green]{low_risk_count}[/green]")
        content.append("")
        
        content.append("[bold]🎯 General Recommendations:[/bold]")
        
        if high_risk_count > 0:
            content.append("  • [red]Manual review required[/red] for high-risk files")
            content.append("  • Consider interviewing students about high-risk submissions")
            content.append("  • Ask students to explain their code structure and decisions")
        
        if high_risk_count > len(successful_results) * 0.5:
            content.append("  • [yellow]High proportion of AI-generated code detected[/yellow]")
            content.append("  • Consider revising assignment guidelines")
            content.append("  • Implement code explanation requirements")
        
        if low_risk_count == len(successful_results):
            content.append("  • [green]All files appear to be human-written[/green]")
            content.append("  • No immediate action required")
        
        panel = Panel(
            "\n".join(content),
            title="🏁 Final Report",
            border_style="bold"
        )
        
        self.console.print(panel)
    
    def generate_json_report(self, results: List[Dict], output_file: str) -> None:
        """Genera reporte en formato JSON"""
        report_data = {
            'timestamp': datetime.now().isoformat(),
            'total_files': len(results),
            'successful_analyses': len([r for r in results if 'error' not in r]),
            'failed_analyses': len([r for r in results if 'error' in r]),
            'results': results,
            'summary_statistics': self._calculate_summary_stats(results)
        }
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(report_data, f, indent=2, ensure_ascii=False)
        
        self.console.print(f"[green]JSON report saved to: {output_file}[/green]")
    
    def generate_csv_report(self, results: List[Dict], output_file: str) -> None:
        """Genera reporte en formato CSV"""
        import csv
        
        with open(output_file, 'w', newline='', encoding='utf-8') as f:
            fieldnames = [
                'file_path', 'overall_score', 'risk_category', 'confidence_level',
                'comments_score', 'structure_score', 'style_score', 'metadata_score',
                'error'
            ]
            
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            
            for result in results:
                if 'error' in result:
                    row = {
                        'file_path': result.get('file_path', ''),
                        'error': result['error']
                    }
                else:
                    row = {
                        'file_path': result.get('file_path', ''),
                        'overall_score': result['overall_score'],
                        'risk_category': result['risk_category'],
                        'confidence_level': result['confidence_level'],
                        'comments_score': result['analysis_details']['comments']['composite_score'],
                        'structure_score': result['analysis_details']['structure']['composite_score'],
                        'style_score': result['analysis_details']['style']['composite_score'],
                        'metadata_score': result['analysis_details']['metadata']['composite_score']
                    }
                
                writer.writerow(row)
        
        self.console.print(f"[green]CSV report saved to: {output_file}[/green]")
    
    def _calculate_summary_stats(self, results: List[Dict]) -> Dict:
        """Calcula estadísticas resumen"""
        successful_results = [r for r in results if 'error' not in r]
        
        if not successful_results:
            return {}
        
        scores = [r['overall_score'] for r in successful_results]
        
        return {
            'mean_score': sum(scores) / len(scores),
            'max_score': max(scores),
            'min_score': min(scores),
            'high_risk_count': sum(1 for s in scores if s > 0.6),
            'medium_risk_count': sum(1 for s in scores if 0.3 < s <= 0.6),
            'low_risk_count': sum(1 for s in scores if s <= 0.3)
        }