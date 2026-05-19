#!/bin/bash

echo "========================================"
echo "Listora AI - Starting Backend Server"
echo "========================================"
echo ""

cd backend

echo "Activating virtual environment..."
source venv/bin/activate

echo ""
echo "Starting FastAPI server on http://localhost:8000"
echo "API Documentation: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

uvicorn app.main:app --reload --reload-dir app --host 0.0.0.0 --port 8000
