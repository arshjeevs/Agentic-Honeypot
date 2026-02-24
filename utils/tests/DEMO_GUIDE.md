# Demo Videos Guide
## Choose the Right Demo for Your Presentation

---

## 📹 Available Demo Scripts

You now have **3 demo scripts** optimized for different presentation scenarios:

### 1. **demo_for_presentation.py** - Full Feature Demo
**Runtime:** ~60 seconds  
**Best For:** 
- Detailed technical presentations
- When you have 1-2 minutes in your pitch
- Showing complete scam lifecycle
- Demonstrating persona quality

**Highlights:**
- 4 scammer messages with full conversations
- Clear "Analysis" sections
- Complete intelligence extraction
- Impact summary at the end

**Run:**
```bash
python utils/tests/demo_for_presentation.py
```

---

### 2. **demo_quick_30sec.py** - Quick Impact Demo
**Runtime:** ~30 seconds  
**Best For:**
- Time-constrained presentations (5-minute pitch)
- Quick proof-of-concept
- Social media clips
- Maximum impact per second

**Highlights:**
- 2 scammer messages (fast-paced)
- Immediate intelligence display
- Compact, no fluff
- Perfect for tight schedules

**Run:**
```bash
python utils/tests/demo_quick_30sec.py
```

---

### 3. **demo_cinematic.py** - Visual Showcase
**Runtime:** ~45 seconds  
**Best For:**
- Professional investor presentations
- Conference demos
- High-production-value videos
- Social media marketing

**Highlights:**
- ASCII art header
- Progress indicators (Step 1/4, 2/4, etc.)
- Boxed sections with borders
- Dramatic "Mission Complete" ending

**Run:**
```bash
python utils/tests/demo_cinematic.py
```

---

## 🎬 Recording Instructions

### Setup Before Recording:

1. **Start Your Server:**
   ```bash
   ./start_server.sh
   ```
   Wait for "Uvicorn running" message

2. **Clear Terminal:**
   ```bash
   clear
   ```

3. **Maximize Terminal Window:**
   - Full screen for best recording
   - Dark terminal background recommended
   - Font size: 14-16pt (readable on video)

### Recording Tools:

**Linux:**
```bash
# Option 1: asciinema (records terminal sessions)
sudo apt install asciinema
asciinema rec demo_video.cast

# Option 2: SimpleScreenRecorder
sudo apt install simplescreenrecorder
# GUI: Select terminal window region

# Option 3: OBS Studio (Professional)
sudo apt install obs-studio
```

**Mac:**
```bash
# QuickTime Player (Built-in)
# File → New Screen Recording → Select region

# Or use terminal recording
brew install asciinema
asciinema rec demo_video.cast
```

**Windows:**
```powershell
# Windows Game Bar: Win + G
# Or download OBS Studio
```

### Recording Best Practices:

1. **Do a Test Run First**
   - Run the script once before recording
   - Make sure server responds quickly
   - Check terminal colors render properly

2. **Clean Environment**
   - Close unnecessary terminal tabs
   - Hide your terminal prompt if cluttered
   - No distracting notifications

3. **Smooth Recording**
   - Don't move mouse during recording
   - Let the script run without interruption
   - Wait 2 seconds before stopping recording

---

## 🎯 Recommended Choice for Hackathon

### For Your 5-Minute Presentation:

**Use: demo_quick_30sec.py**

**Why:**
- ✅ 30 seconds = 10% of your 5-minute window (perfect allocation)
- ✅ Shows all key features (detection, engagement, extraction)
- ✅ Fast-paced = keeps judges engaged
- ✅ Leaves 4:30 for your narration and slides

**Alternative:**
If you have 45-60 seconds available, use **demo_cinematic.py** for maximum wow factor.

---

## 📝 Narration Script (While Demo Plays)

### For demo_quick_30sec.py:

**As scammer's first message appears:**
> "Watch as our honeypot receives a scam message..."

**As Edna replies:**
> "Our AI 'Edna' pretends to be confused, keeping the scammer engaged..."

**As scammer's second message appears:**
> "The scammer reveals their payment details and phone number..."

**As intelligence appears:**
> "And we've extracted actionable intelligence for law enforcement."

**Total narration: 15 seconds**  
**Demo runtime: 30 seconds**  
**Combined: 45 seconds (perfect for 5-min presentation)**

---

## 🎨 Video Editing Tips

### If You Edit the Recording:

1. **Add Title Card (3 seconds before demo):**
   ```
   🚨 LIVE DEMONSTRATION
   Agentic Honeypot in Action
   ```

2. **Highlight Intelligence (Use video editor):**
   - Yellow box around extracted UPI ID
   - Circle the phone number
   - Arrow pointing to "✓ COMPLETE"

3. **Add Closing Text (2 seconds after demo):**
   ```
   ✓ Real-time detection
   ✓ Intelligence extraction
   ✓ Law enforcement ready
   ```

4. **Background Music (Optional):**
   - Subtle tech/cyber music
   - Low volume (don't overpower narration)
   - Royalty-free: YouTube Audio Library

---

## 🔍 What Judges Will See

### Key Moments to Highlight in Your Narration:

1. **Scam Detection** (First 5 seconds)
   - "Notice the urgency tactics and KYC keywords"

2. **Persona Engagement** (10-15 seconds)
   - "Edna's confused responses keep the scammer talking"

3. **Intelligence Extraction** (20-25 seconds)
   - "UPI ID and phone number automatically extracted"

4. **Callback** (Final 5 seconds)
   - "Intelligence immediately sent to authorities"

---

## 📊 Demo Comparison

| Feature | demo_for_presentation.py | demo_quick_30sec.py | demo_cinematic.py |
|---------|--------------------------|---------------------|-------------------|
| **Runtime** | ~60 sec | ~30 sec | ~45 sec |
| **Messages** | 4 exchanges | 2 exchanges | 2 exchanges |
| **Visual Style** | Clean, professional | Compact, efficient | Dramatic, styled |
| **Best For** | Technical deep-dive | Time-constrained | Investor pitch |
| **Narration** | Needs commentary | Self-explanatory | Minimal needed |
| **Production** | Medium | Low | High |

---

## 🚀 Quick Start Commands

**Right now, record a test video:**

```bash
# 1. Start server (if not running)
./start_server.sh

# 2. Open new terminal, run quick demo
clear && python utils/tests/demo_quick_30sec.py

# 3. If it works well, record it:
# (Use your preferred recording tool)
```

---

## ✅ Checklist Before Final Recording

- [ ] Server is running and responding in <500ms
- [ ] Terminal colors render properly (not broken ANSI codes)
- [ ] Font size is readable (14-16pt)
- [ ] No sensitive data visible (API keys, etc.)
- [ ] Test run completed successfully
- [ ] Recording software ready
- [ ] Timer ready (to confirm 30/45/60 sec duration)
- [ ] Narration script prepared (if using voiceover)

---

## 🎤 Pro Tips

1. **Pre-record vs Live Demo:**
   - Pre-recorded video = safer (no network issues during presentation)
   - Live demo = impressive but risky (what if server lags?)
   - **Recommendation:** Pre-record the demo, practice live narration

2. **Backup Plan:**
   - If demo fails during presentation: show pre-recorded video
   - If video fails: fall back to test_honeypot_api.py screenshots

3. **Make It Memorable:**
   - Use the Edna character in your narration
   - Say "72-year-old confused grandmother" (humanizes the tech)
   - Emphasize "wasting scammer's time" (judges love this angle)

---

## 🏆 Final Recommendation

**For your hackathon submission:**

1. **Record:** `demo_cinematic.py` (most impressive visually)
2. **Timing:** Practice to fit within 45 seconds
3. **Narration:** Prepare 15-second voice-over script
4. **Backup:** Have `demo_quick_30sec.py` screenshots ready

**This combination:**
- Shows technical competence (working system)
- Demonstrates design thinking (persona, intelligence)
- Proves real-world value (extracted scammer data)
- Impresses judges (cinematic presentation)

---

**Good luck with your recording! 🎬**

