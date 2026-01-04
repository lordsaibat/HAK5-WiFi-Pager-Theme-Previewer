#!/bin/bash
# Quick start script for HAK5 WiFi Pager Theme Viewer

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║   HAK5 WiFi Pager Theme Visual Renderer - Quick Start        ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""
echo "Starting web server..."
echo ""

# Check if Python 3 is available
if command -v python3 &> /dev/null; then
    echo "✓ Python 3 found"
    python3 serve.py
elif command -v python &> /dev/null; then
    echo "✓ Python found"
    python serve.py
else
    echo "✗ Python not found!"
    echo ""
    echo "Please install Python 3 or start a web server manually:"
    echo "  - Node.js: npx http-server -p 8000"
    echo "  - PHP: php -S localhost:8000"
    echo ""
    echo "Then open: http://localhost:8000/index.html"
    exit 1
fi
