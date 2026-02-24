#!/bin/bash
# Unified startup script for Agentic Honeypot with uvicorn + static ngrok tunnel

echo "=========================================="
echo "Agentic Honeypot - Starting Services"
echo "=========================================="
echo ""

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Create logs directory if it doesn't exist
mkdir -p utils/logs

# ============================================
# CONFIGURATION
# ============================================
# Read static domain from .env
if [ -f .env ]; then
    STATIC_DOMAIN=$(grep "^NGROK_DOMAIN=" .env | cut -d'=' -f2 | tr -d ' "')
fi

if [ -z "$STATIC_DOMAIN" ]; then
    echo -e "${RED}✗ NGROK_DOMAIN not found in .env${NC}"
    echo ""
    echo "Setup static domain:"
    echo "  1. Visit: https://dashboard.ngrok.com/domains"
    echo "  2. Create a free domain"
    echo "  3. Add to .env: NGROK_DOMAIN=your-domain.ngrok-free.app"
    echo ""
    exit 1
fi

# Function to check if a command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check Python
if ! command_exists python3; then
    echo -e "${RED}✗ Python3 not found${NC}"
    exit 1
fi
echo -e "${GREEN}✓${NC} Python3 found"

# Check uvicorn
if ! python3 -c "import uvicorn" 2>/dev/null; then
    echo -e "${RED}✗ uvicorn not installed${NC}"
    echo "  Install with: pip install uvicorn"
    exit 1
fi
echo -e "${GREEN}✓${NC} uvicorn installed"

# Check ngrok
if ! command_exists ngrok; then
    echo -e "${RED}✗ ngrok not found${NC}"
    echo ""
    echo "Install ngrok:"
    echo "  1. Visit: https://ngrok.com/download"
    echo "  2. Or use: sudo snap install ngrok (Linux)"
    echo "  3. Configure: ngrok config add-authtoken YOUR_TOKEN"
    exit 1
fi
echo -e "${GREEN}✓${NC} ngrok installed"

# Check if ngrok is configured
if ! ngrok config check &>/dev/null; then
    echo -e "${RED}✗ ngrok not configured${NC}"
    echo ""
    echo "Configure ngrok:"
    echo "  1. Visit: https://dashboard.ngrok.com/get-started/your-authtoken"
    echo "  2. Copy your authtoken"
    echo "  3. Run: ngrok config add-authtoken YOUR_TOKEN_HERE"
    echo ""
    exit 1
fi
echo -e "${GREEN}✓${NC} ngrok configured"
echo -e "${GREEN}✓${NC} Static domain: ${BLUE}$STATIC_DOMAIN${NC}"

echo ""
echo "=========================================="
echo "Starting Services"
echo "=========================================="
echo ""

# Stop any existing processes
echo "Stopping existing services..."
pkill -f "uvicorn app.main" 2>/dev/null
pkill -f ngrok 2>/dev/null
sleep 2

# Start uvicorn server
echo "Starting FastAPI server..."
cd /home/arshjeevs/agentic-honeypot
python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000 > utils/logs/uvicorn.log 2>&1 &
UVICORN_PID=$!

# Wait for server to start
sleep 3

# Check if server is running
if ! ps -p $UVICORN_PID > /dev/null; then
    echo -e "${RED}✗ Failed to start FastAPI server${NC}"
    echo "Check logs: tail -20 utils/logs/uvicorn.log"
    exit 1
fi
echo -e "${GREEN}✓${NC} FastAPI server running (PID: $UVICORN_PID)"

# Start ngrok tunnel with STATIC domain
echo "Starting ngrok tunnel with static domain..."
ngrok http 8000 --domain=$STATIC_DOMAIN --log=stdout > utils/logs/ngrok.log 2>&1 &
NGROK_PID=$!

# Wait for ngrok to start
sleep 5

# Verify ngrok is running
if ! ps -p $NGROK_PID > /dev/null; then
    echo -e "${RED}✗ Failed to start ngrok${NC}"
    echo "Check logs: tail -20 utils/logs/ngrok.log"
    exit 1
fi
echo -e "${GREEN}✓${NC} ngrok tunnel running (PID: $NGROK_PID)"

# Build the public URL
PUBLIC_URL="https://$STATIC_DOMAIN"

echo ""
echo "=========================================="
echo "🚀 Server is Live!"
echo "=========================================="
echo ""
echo -e "Public URL: ${BLUE}$PUBLIC_URL${NC}"
echo "Local URL:  http://localhost:8000"
echo "Dashboard:  http://localhost:4040"
echo ""
echo "=========================================="
echo "Endpoints"
echo "=========================================="
echo ""
echo "Health:     $PUBLIC_URL/health"
echo "Honeypot:   $PUBLIC_URL/honeypot/message"
echo "Finalize:   $PUBLIC_URL/finalize"
echo "API Docs:   $PUBLIC_URL/docs"
echo ""
echo "=========================================="
echo "Configuration"
echo "=========================================="
echo ""
echo "API Key:    my_secret_hackathon_key"
echo "uvicorn:    PID $UVICORN_PID"
echo "ngrok:      PID $NGROK_PID"
echo ""
echo "=========================================="
echo "Logs"
echo "=========================================="
echo ""
echo "uvicorn:    tail -f utils/logs/uvicorn.log"
echo "ngrok:      tail -f utils/logs/ngrok.log"
echo ""
echo "=========================================="
echo "Management"
echo "=========================================="
echo ""
echo "Stop all:   ./stop_server.sh"
echo "Or manual:  pkill -f 'uvicorn|ngrok'"
echo ""
echo "=========================================="
echo ""
echo "Ready for hackathon submission!"
echo ""
