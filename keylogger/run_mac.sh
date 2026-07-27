#!/bin/bash
set -e

VENV_DIR="venv"

if command -v python3 &> /dev/null; then
    echo "Python3 already installed: $(python3 --version)"
else
    echo "Python3 not found. Installing via Homebrew..."
    
    if ! command -v brew &> /dev/null; then
        echo "Homebrew not found. Installing Homebrew..."
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    fi
    
    brew install python3
fi

if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment..."
    python3 -m venv "$VENV_DIR"
fi

source "$VENV_DIR/bin/activate"

pip install --upgrade pip

echo "Installing dependencies..."
pip install -r requirements.txt

echo "Running main.py..."
python main.py