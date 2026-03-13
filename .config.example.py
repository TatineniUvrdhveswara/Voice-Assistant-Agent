# config.example.py
# Copy this file, rename it to config.py, and fill in your details

GROQ_API_KEY  = "your_groq_api_key_here"   # Get free key at console.groq.com
GROQ_MODEL    = "llama-3.3-70b-versatile"
WHISPER_MODEL = "base"

# JARVIS settings
JARVIS_NAME      = "Jarvis"
WAKE_WORD        = "jarvis"
PAUSE_WORDS      = ["pause", "wait", "hold on", "stop listening"]
RESUME_WORDS     = ["resume", "continue", "i'm back", "wake up"]
EXIT_WORDS       = ["exit", "quit", "bye", "goodbye", "shutdown", "power off"]
COMMAND_DURATION = 6
WAKE_DURATION    = 4