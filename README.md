# Agentic Honeypot - Scam Detection API

> AI-powered honeypot for detecting scams, engaging scammers, and extracting intelligence in real-time.

**Hackathon Project** | **FastAPI + GROQ + ngrok**

---

## 🎯 Overview

This system:
1. **Detects** scam intent in messages (phishing, fraud, social engineering)
2. **Engages** scammers with believable AI-generated responses
3. **Extracts** intelligence (UPI IDs, phone numbers, phishing links, etc.)
4. **Reports** findings to GUVI evaluation platform

**Permanent URL:** `https://turretless-transformable-lovie.ngrok-free.dev`

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- ngrok account (free) - Already configured with static domain
- GROQ API key

### 1. Setup Environment
```bash
# .env file already configured with:
# - API_SECRET_KEY=my_secret_hackathon_key
# - GROQ_API_KEY=gsk_...
# - BASE_URL=https://turretless-transformable-lovie.ngrok-free.dev
```

### 2. Start Server
```bash
# Start both uvicorn + ngrok with static domain
./start_server.sh
```

### 3. Verify
```bash
# Test health endpoint
curl https://turretless-transformable-lovie.ngrok-free.dev/health

# Run comprehensive tests
python utils/tests/test_complete_system.py
```

---

## 📋 API Endpoints

### 🟢 Health Check
```bash
GET /health
curl https://turretless-transformable-lovie.ngrok-free.dev/health
```

### 🔵 Chat - Detect & Engage
```bash
POST /chat
Headers: x-api-key: my_secret_hackathon_key

# Request
{
  "sessionId": "session-123",
  "message": {
    "sender": "scammer",
    "text": "URGENT: Your account blocked. Share OTP now!",
    "timestamp": "2026-02-02T10:00:00Z"
  },
  "conversationHistory": [],
  "metadata": {"channel": "SMS", "language": "English", "locale": "IN"}
}

# Response
{
  "status": "success",
  "reply": "Oh no! What should I do?"
}
```

### 🟣 Finalize - Send Intelligence to GUVI
```bash
POST /finalize
Headers: x-api-key: my_secret_hackathon_key

# Request
{
  "sessionId": "session-123",
  "agentNotes": "Scammer used urgency tactics"
}

# Response - Includes GUVI callback result
{
  "status": "success",
  "payload": {
    "sessionId": "session-123",
    "scamDetected": true,
    "totalMessagesExchanged": 3,
    "extractedIntelligence": {
      "upiIds": ["scammer@upi"],
      "phoneNumbers": ["+919876543210"],
      "phishingLinks": ["http://fake.com"],
      "bankAccounts": [],
      "suspiciousKeywords": ["urgent", "blocked", "otp"]
    },
    "agentNotes": "Scammer used urgency tactics"
  }
}
```

---

## 🏗️ Project Structure

```
agentic-honeypot/
├── app/
│   ├── main.py              # FastAPI endpoints
│   ├── config.py            # Settings
│   ├── schemas.py           # Data models
│   └── services/
│       ├── scam_detection.py   # Pattern detection
│       ├── llm.py              # GROQ AI responses
│       ├── intelligence.py     # Extract UPI/phone/links
│       └── reporting.py        # GUVI callback
├── utils/
│   ├── logs/                # Server logs
│   └── tests/               # Test scripts
├── start_server.sh          # Start uvicorn + ngrok
├── start_ngrok_static.sh    # Static domain ngrok
├── stop_server.sh           # Stop all services
└── .env                     # Configuration
```

---

## 🧪 Testing

### Run All Tests
```bash
python utils/tests/test_complete_system.py
```

Tests include:
1. ✅ Obvious scam detection (urgency + threats)
2. ✅ Legitimate message handling
3. ✅ Phishing link detection
4. ✅ KYC/Aadhar fraud
5. ✅ Call redirection scams

### Manual Test Flow
```bash
# 1. First message - Detect scam
curl -X POST https://turretless-transformable-lovie.ngrok-free.dev/chat \
  -H "x-api-key: my_secret_hackathon_key" \
  -H "Content-Type: application/json" \
  -d '{
    "sessionId": "test-123",
    "message": {
      "sender": "scammer",
      "text": "Your account blocked. Share OTP!",
      "timestamp": "2026-02-02T10:00:00Z"
    },
    "conversationHistory": [],
    "metadata": {"channel": "SMS", "language": "English", "locale": "IN"}
  }'

# 2. Follow-up - Extract intelligence
curl -X POST https://turretless-transformable-lovie.ngrok-free.dev/chat \
  -H "x-api-key: my_secret_hackathon_key" \
  -H "Content-Type: application/json" \
  -d '{
    "sessionId": "test-123",
    "message": {
      "sender": "scammer",
      "text": "Pay Rs 5000 to scammer@upi",
      "timestamp": "2026-02-02T10:01:00Z"
    },
    "conversationHistory": [...],
    "metadata": {"channel": "SMS", "language": "English", "locale": "IN"}
  }'

# 3. Finalize - Send to GUVI
curl -X POST https://turretless-transformable-lovie.ngrok-free.dev/finalize \
  -H "x-api-key: my_secret_hackathon_key" \
  -H "Content-Type: application/json" \
  -d '{
    "sessionId": "test-123",
    "agentNotes": "UPI scam with payment redirection"
  }'
```

---

## 🔧 Management Commands

```bash
# Start services
./start_server.sh                    # Everything
python -m uvicorn app.main:app       # API only
./start_ngrok_static.sh              # Tunnel only

# Stop services
./stop_server.sh                     # Everything
pkill -f "uvicorn|ngrok"            # Force stop

# Check status
ps aux | grep -E "(uvicorn|ngrok)"
curl http://localhost:8000/health    # Local
curl http://localhost:4040           # ngrok dashboard

# View logs
tail -f utils/logs/uvicorn.log
tail -f utils/logs/ngrok.log
```

---

## 🌐 ngrok Static Domain Setup

Your permanent domain: `turretless-transformable-lovie.ngrok-free.dev`

**Already configured in:**
- ✅ `start_ngrok_static.sh` 
- ✅ `.env` file

**To use it:**
```bash
./start_ngrok_static.sh
# URL never changes on restart!
```

**Benefits:**
- ✅ URL stays the same forever
- ✅ No need to update GUVI after restart
- ✅ Free tier includes 1 static domain

---

## 📊 Evaluation Criteria

| Criterion | Implementation | Status |
|-----------|----------------|--------|
| Scam detection | Pattern matching + LLM analysis | ✅ |
| AI engagement | GROQ LLM with conversation history | ✅ |
| Intelligence extraction | Regex + entity recognition | ✅ |
| API stability | FastAPI + error handling | ✅ |
| Response time | Sub-second (GROQ dependent) | ✅ |
| GUVI callback | Mandatory POST to evaluation endpoint | ✅ |

---

## 🛠️ Troubleshooting

**Server won't start**
```bash
# Check if port is in use
lsof -i :8000
pkill -f uvicorn

# Check logs
tail -f utils/logs/uvicorn.log
```

**ngrok issues**
```bash
# Reconfigure auth token
ngrok config add-authtoken YOUR_TOKEN

# Check dashboard
curl http://localhost:4040
```

**GROQ API errors**
- Verify API key in `.env`
- Check credits at https://console.groq.com/
- Rate limits: 30 req/min (free tier)

**Tests failing**
```bash
# Update BASE_URL in .env
BASE_URL=https://turretless-transformable-lovie.ngrok-free.dev

# Run debug mode
python utils/tests/test_complete_system.py --debug
```

---

## 🎓 Hackathon Compliance

✅ **All requirements met:**
- Detects scam intent
- Activates autonomous AI agent
- Maintains human-like persona
- Handles multi-turn conversations
- Extracts intelligence (UPI, phone, links, keywords)
- Returns structured JSON
- API key authentication
- **MANDATORY: Sends final results to GUVI**

**Callback endpoint:** `POST https://hackathon.guvi.in/api/updateHoneyPotFinalResult`

---

## 📝 Environment Variables

```bash
# Required
API_SECRET_KEY=my_secret_hackathon_key
GROQ_API_KEY=gsk_...

# Optional
GROQ_MODEL=llama-3.3-70b-versatile
BASE_URL=https://turretless-transformable-lovie.ngrok-free.dev
```

---

## 🚀 Deployment Checklist

- [x] Server starts successfully
- [x] ngrok tunnel with static domain
- [x] Health endpoint accessible
- [x] Scam detection working
- [x] AI responses natural
- [x] Intelligence extraction accurate
- [x] GUVI callback implemented
- [x] Tests passing
- [x] Permanent URL configured

---

## 📞 Support

**Check logs:**
```bash
tail -f utils/logs/uvicorn.log  # API server
tail -f utils/logs/ngrok.log    # Tunnel
```

**Test connectivity:**
```bash
curl https://turretless-transformable-lovie.ngrok-free.dev/health
```

**Run diagnostics:**
```bash
python utils/tests/test_complete_system.py --debug
```

---

**Built with:** FastAPI + GROQ AI + ngrok  
**Status:** ✅ Production Ready  
**URL:** https://turretless-transformable-lovie.ngrok-free.dev


│       ├── test_guvi_direct.py
│       └── test_guvi_api.py
├── start_server.sh          # Unified startup script
├── stop_server.sh           # Stop all services
├── start_ngrok.sh           # ngrok-only startup
├── .env                     # Environment variables
├── pyproject.toml           # Dependencies
└── README.md               # This file
```

---

## 🧪 Testing

### Update Test Files
After starting the server, update the test files with your ngrok URL:

1. Open [utils/tests/test_guvi_direct.py](utils/tests/test_guvi_direct.py)
2. Replace `YOUR_NGROK_URL.ngrok-free.app` with your actual URL
3. Same for [utils/tests/test_guvi_api.py](utils/tests/test_guvi_api.py)

### Run Tests
```bash
# Direct API test
python utils/tests/test_guvi_direct.py

# GUVI integration test
python utils/tests/test_guvi_api.py

# Quick validation
python utils/tests/quick_test.py
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```bash
# GROQ API Key (Required)
GROQ_API_KEY=gsk_...your_key_here

# API Authentication (Optional - defaults shown)
API_KEY=my_secret_hackathon_key

# GUVI Callback (Optional - for hackathon)
GUVI_CALLBACK_URL=https://hackathon.guvi.in/api/updateHoneyPotFinalResult
```

---

## 🛠️ Useful Commands

### Check Services
```bash
# Check if uvicorn is running
ps aux | grep uvicorn

# Check if ngrok is running
ps aux | grep ngrok

# Get current ngrok URL
curl -s http://localhost:4040/api/tunnels | grep public_url
```

### View Logs
```bash
# uvicorn logs
tail -f utils/logs/uvicorn.log

# ngrok logs
tail -f utils/logs/ngrok.log

# Live request monitoring
tail -f utils/logs/uvicorn.log | grep POST
```

### ngrok Dashboard
Visit: http://localhost:4040
- View live requests
- Inspect traffic
- Replay requests

---

## 🚨 Troubleshooting

### ngrok not configured
```bash
# Get your auth token from: https://dashboard.ngrok.com/get-started/your-authtoken
ngrok config add-authtoken YOUR_TOKEN_HERE
```

### Port 8000 already in use
```bash
# Kill existing process
pkill -f "uvicorn app.main"
# Or find and kill by PID
lsof -i :8000
kill -9 <PID>
```

### GROQ API errors
- Check your API key in `.env`
- Verify you have credits: https://console.groq.com/
- Check rate limits (free tier: 30 req/min)

### Can't access public URL
1. Verify server is running: `curl http://localhost:8000/health`
2. Check ngrok dashboard: http://localhost:4040
3. Restart services: `./stop_server.sh && ./start_server.sh`

---

## 🎯 Features

- **Real-time Scam Detection**: Identifies phishing, fraud, and social engineering attempts
- **AI-Powered Responses**: Uses GROQ LLM to engage naturally with scammers
- **Pattern Recognition**: Detects urgency, threats, financial requests, and more
- **Session Management**: Tracks conversation context and builds intelligence over time
- **GUVI Integration**: Automatic reporting of findings to hackathon platform
- **Comprehensive Logging**: Full request/response logging for analysis
- **Production-Ready**: Built with FastAPI, proper error handling, and security

---

## 🔒 Security Notes

- API key authentication on all endpoints
- Rate limiting should be added for production
- ngrok URLs are public - use auth tokens in production
- Never commit `.env` files to version control
- GROQ API key should be kept secure

---

## 📚 API Documentation

Interactive API documentation available at:
- Swagger UI: `https://YOUR_ID.ngrok-free.app/docs`
- ReDoc: `https://YOUR_ID.ngrok-free.app/redoc`

---

## 🌐 ngrok vs Cloudflare

This project now uses **ngrok** for tunneling:

| Feature | ngrok | Cloudflare Tunnel |
|---------|-------|-------------------|
| Setup | Simple auth token | Requires account |
| URL Stability | Stable (free tier) | Changes on restart (free) |
| Dashboard | ✓ Built-in | ✗ Not for quick tunnels |
| Request Inspection | ✓ Excellent | ✗ Limited |
| Free Tier | ✓ Generous | ✓ Good |

For production, consider:
- ngrok paid tier ($8/mo) for reserved domains
- Cloudflare named tunnels (free with account)
- VPS hosting for full control

---

## 📝 License

This project is part of a hackathon submission. Check with organizers for licensing terms.

---

## 🤝 Contributing

This is a hackathon project. For improvements:
1. Test locally with `./start_server.sh`
2. Update test files with your ngrok URL
3. Run test suite to verify changes
4. Document any new features

---

## 📞 Support

For issues:
1. Check [troubleshooting section](#-troubleshooting)
2. View logs in `utils/logs/`
3. Test with `utils/tests/quick_test.py`
4. Verify all services are running

---

**Built with FastAPI + GROQ + ngrok**  
**Powered by AI for AI Safety** 🛡️
