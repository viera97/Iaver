**IAVER** (IA Verificator) es una herramienta para detectar si el código de mis estudiantes fue generado por Inteligencia Artificial.

## Características Principales

- **Análisis Multi-Lenguaje**: Soporte para Python, Java, JavaScript/TypeScript, C/C++
- **Algoritmos Especializados**: Detecta patrones específicos para cada lenguaje
- **Análisis Integral**: Evalúa comentarios, estructura, estilo y características del código
- **Reportes Detallados**: Informes en consola, JSON y CSV
- **Interfaz CLI Intuitiva**: Fácil de usar desde línea de comandos
- **Análisis Batch**: Procesa múltiples archivos o directorios completos

## Instalación

### Requisitos Previos

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) - Fast Python package manager

### Instalación con uv

```bash
# Clonar o descargar el proyecto
cd iaver

# Crear entorno virtual con uv
uv venv

# Activar entorno virtual
source .venv/bin/activate  # Linux/Mac
# o
.venv\Scripts\activate     # Windows

# Instalar dependencias con uv
uv pip install -e .
```

### Instalación Alternativa (pip)

```bash
# Si prefieres usar pip
python -m venv venv
source venv/bin/activate
pip install -e .
```

## Uso

```bash
# Ver lenguajes soportados
iaver languages

# Analizar un archivo individual
iaver analyze-file mi_codigo.py
iaver analyze-file MiClase.java
iaver analyze-file script.js

# Guardar reporte en JSON
iaver analyze-file mi_codigo.py --format json --output reporte.json

# Guardar reporte en CSV
iaver analyze-file mi_codigo.py --format csv --output reporte.csv
```

### Analizar Directorios

```bash
# Analizar todos los archivos soportados en un directorio (recursivo por defecto)
iaver analyze-directory ./tareas_estudiantes/

# Solo directorio actual (sin subcarpetas)
iaver analyze-directory ./proyecto/ --no-recursive

# Solo archivos específicos
iaver analyze-directory ./src/ --extensions .py,.java,.js

# Generar reporte JSON
iaver analyze-directory ./tareas/ --format json --output analisis_completo.json
```

### Analizar Múltiples Archivos

```bash
# Analizar archivos específicos
iaver analyze-files tarea1.py Tarea2.java script.js

# Con reporte CSV
iaver analyze-files *.py *.java --format csv --output resultados.csv
```

### Análisis de Código Directo

```bash
# Desde string con especificación de lenguaje
iaver analyze-code --code "public class Test { }" --language java

# Desde stdin (para pipes)
cat mi_archivo.py | iaver analyze-code --stdin
```
