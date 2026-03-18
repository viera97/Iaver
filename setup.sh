#!/bin/bash
# Script de setup para IAVER

echo "🚀 Configurando IAVER - AI Code Detection Tool"
echo "=============================================="

# Verificar Python
echo "📋 Verificando Python..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 no está instalado"
    echo "Por favor instala Python 3.11+ antes de continuar"
    exit 1
fi

PYTHON_VERSION=$(python3 -c "import sys; print('.'.join(map(str, sys.version_info[:2])))")
echo "✅ Python $PYTHON_VERSION encontrado"

# Verificar pip
echo "📋 Verificando pip..."
if ! command -v pip3 &> /dev/null; then
    echo "❌ Error: pip3 no está instalado"
    echo "Por favor instala pip antes de continuar"
    exit 1
fi

echo "✅ pip encontrado"

# Crear entorno virtual (opcional)
read -p "¿Deseas crear un entorno virtual? (y/N): " CREATE_VENV
if [[ $CREATE_VENV == "y" || $CREATE_VENV == "Y" ]]; then
    echo "📦 Creando entorno virtual..."
    python3 -m venv venv
    source venv/bin/activate
    echo "✅ Entorno virtual activado"
fi

# Instalar dependencias
echo "📦 Instalando dependencias..."
pip3 install -e .

if [ $? -eq 0 ]; then
    echo "✅ Instalación completada exitosamente"
else
    echo "❌ Error durante la instalación"
    exit 1
fi

# Descargar datos de NLTK
echo "📚 Configurando NLTK..."
python3 -c "import nltk; nltk.download('punkt', quiet=True); nltk.download('stopwords', quiet=True)" 2>/dev/null

# Verificar instalación
echo "🔍 Verificando instalación..."
if command -v iaver &> /dev/null; then
    echo "✅ IAVER instalado correctamente"
    echo ""
    echo "🎉 ¡Instalación completada!"
    echo ""
    echo "📖 Uso básico:"
    echo "  iaver analyze-file mi_archivo.py"
    echo "  iaver analyze-directory ./mi_proyecto/"
    echo "  iaver demo"
    echo ""
    echo "Para más información: iaver --help"
else
    echo "❌ Error: IAVER no se instaló correctamente"
    echo "Intenta ejecutar: pip3 install -e ."
    exit 1
fi