#!/bin/bash

set -e  # Stop if any command fails

echo "🔍 Running flake8..."
flake8 src tests

echo "🎨 Checking formatting with black..."
black --check .

echo "🧠 Running mypy..."
#mypy src
python -m mypy src

echo "🔒 Running bandit security scan..."
bandit -r src

echo "🧪 Running tests with pytest..."
pytest -v

echo "🧪 Running tests with coverage..."
pytest --cov=src --cov-report=html

echo "✅ All checks passed successfully!"
