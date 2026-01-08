#!/bin/bash

# 如果存在虚拟环境则激活
if [ -d "venv" ]; then
    echo "Activating virtual environment..."
    source venv/bin/activate
fi

echo "Installing dependencies from requirements.txt..."
pip install -r requirements.txt

echo "Installation complete."
echo "Next step: Run 'python download_model.py' to download the model."
