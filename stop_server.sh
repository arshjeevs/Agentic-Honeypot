#!/bin/bash
# Stop all services

echo "=========================================="
echo "Stopping Agentic Honeypot Services"
echo "=========================================="
echo ""

# Stop uvicorn
echo -n "Stopping FastAPI server... "
pkill -f "uvicorn app.main" 2>/dev/null
if [ $? -eq 0 ]; then
    echo "✓"
else
    echo "not running"
fi

# Stop ngrok
echo -n "Stopping ngrok tunnel... "
pkill -f ngrok 2>/dev/null
if [ $? -eq 0 ]; then
    echo "✓"
else
    echo "not running"
fi

echo ""
echo "✓ All services stopped"
echo ""
