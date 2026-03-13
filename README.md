# 🤖 JARVIS — AI Voice Assistant for Windows

Control your Windows laptop with your voice, powered by AI.
Inspired by Iron Man's JARVIS.

## ✨ Features
- 🎤 Wake word activation — say "Jarvis" to activate
- 🧠 AI powered by Groq (Llama 3) — Free
- 🔊 Offline speech recognition via Whisper
- ⏸️ Pause and Resume support
- 💻 Controls Windows via PowerShell
- 🚀 Auto-starts when laptop unlocks

## 🛠️ Tech Stack
| Tool | Purpose |
|---|---|
| Groq API (Free) | LLM Brain |
| LangChain | AI Agent |
| OpenAI Whisper | Speech to Text |
| pyttsx3 | Text to Speech |
| PowerShell | System Control |

## ⚙️ Setup

### 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/jarvis-voice-agent.git
cd jarvis-voice-agent

### 2. Create virtual environment
py -3.11 -m venv venv
venv\Scripts\activate

### 3. Install dependencies
pip install -r requirements.txt

### 4. Configure API key
cp config.example.py config.py
# Edit config.py and add your free Groq API key from console.groq.com

### 5. Run JARVIS
python main.py

## 🎤 Voice Commands
| Say | Action |
|---|---|
| "Jarvis" | Wake up |
| "Open Chrome" | Launch Chrome |
| "Battery level" | Check battery |
| "Open Bluetooth" | Bluetooth settings |
| "Mute volume" | Mute audio |
| "pause" | Pause JARVIS |
| "resume" | Resume JARVIS |
| "goodbye" | Shutdown |

## 📝 License
MIT
