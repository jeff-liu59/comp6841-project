#!/bin/bash
set -e

VENV_DIR="venv"

if command -v python &> /dev/null; then
    echo "Python already installed: $(python --version)"
else
    echo "Python not found. Installing via winget..."

    if ! command -v winget &> /dev/null; then
        echo "winget not found. Please install Python manually from https://www.python.org/downloads/"
        exit 1
    fi

    winget install -e --id Python.Python.3.12
fi

if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment..."
    python -m venv "$VENV_DIR"
fi

source "$VENV_DIR/Scripts/activate"

pip install --upgrade pip

echo "Installing dependencies..."
pip install -r requirements.txt

echo "Running main.py..."
python main.py