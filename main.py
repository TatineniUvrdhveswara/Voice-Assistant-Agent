# main.py — JARVIS AI Assistant
import time
import sys
from agent import create_agent
from voice_input import listen_for_wake_word, listen_for_command
from voice_output import speak
from config import (
    JARVIS_NAME, WAKE_WORD,
    PAUSE_WORDS, RESUME_WORDS, EXIT_WORDS
)

# ── States ───────────────────────────────────────
SLEEPING = "sleeping"   # waiting for wake word
ACTIVE   = "active"     # processing commands
PAUSED   = "paused"     # paused, waiting for resume

def contains_any(text, word_list):
    """Check if text contains any word from the list."""
    return any(word in text for word in word_list)


def print_banner():
    print("\n" + "="*60)
    print(f"  🤖  {JARVIS_NAME.upper()} — AI VOICE ASSISTANT")
    print("="*60)
    print(f"  Wake word : say '{WAKE_WORD}'")
    print(f"  Pause     : say 'pause' or 'wait'")
    print(f"  Resume    : say 'resume' or 'continue'")
    print(f"  Exit      : say 'exit' or 'goodbye'")
    print("="*60 + "\n")


def main():
    print_banner()

    # Initialize agent
    print("⚙️  Initializing JARVIS...")
    agent = create_agent()
    print("✅ JARVIS systems online!\n")

    state = SLEEPING
    print(f"😴 JARVIS sleeping... say '{WAKE_WORD}' to activate")

    while True:
        try:

            # ════════════════════════════════
            # SLEEPING — listen for wake word
            # ════════════════════════════════
            if state == SLEEPING:
                text = listen_for_wake_word()

                if text:
                    # flexible match — checks if wake word is anywhere in text
                    # also handles mishearing like "davis", "travis", "harris"
                    wake_variants = [
                        "jarvis", "davis", "travis", "harris",
                        "service", "harvey", "cardiac", "jarvis"
                    ]
                    if contains_any(text, wake_variants):
                        state = ACTIVE
                        print(f"\n✅ Wake word detected!")
                        speak("Online and ready, sir. How can I assist you?")
                        print("🟢 JARVIS ACTIVE — speak your command")

            # ════════════════════════════════
            # ACTIVE — listen for commands
            # ════════════════════════════════
            elif state == ACTIVE:
                command = listen_for_command()

                if not command:
                    continue

                # Check EXIT
                if contains_any(command, EXIT_WORDS):
                    speak("Shutting down. Goodbye sir. It was a pleasure.")
                    print("\n👋 JARVIS offline.")
                    sys.exit(0)

                # Check PAUSE
                if contains_any(command, PAUSE_WORDS):
                    state = PAUSED
                    speak("Of course sir. I will wait. Say resume when you need me.")
                    print("⏸️  JARVIS PAUSED — say 'resume' to continue")
                    continue

                # Check SLEEP (go back to wake word mode)
                if "sleep" in command or "go to sleep" in command:
                    state = SLEEPING
                    speak("Going to sleep sir. Say JARVIS to wake me up.")
                    print(f"😴 JARVIS sleeping... say '{WAKE_WORD}' to activate")
                    continue

                # Send command to agent
                print(f"\n🧠 Processing: \"{command}\"")
                speak("On it, sir.")

                try:
                    result = agent.invoke({"input": command})
                    answer = result.get("output", "Task completed sir.")
                    print(f"\n✅ {answer}")
                    speak(answer)

                except Exception as e:
                    print(f"❌ Error: {e}")
                    speak("I encountered a problem sir. Please try again.")

            # ════════════════════════════════
            # PAUSED — wait for resume
            # ════════════════════════════════
            elif state == PAUSED:
                text = listen_for_wake_word()

                if not text:
                    continue

                # Resume on resume words OR wake word
                if contains_any(text, RESUME_WORDS) or contains_any(text, [WAKE_WORD]):
                    state = ACTIVE
                    speak("Welcome back sir. Ready for your commands.")
                    print("🟢 JARVIS ACTIVE — speak your command")

        except KeyboardInterrupt:
            speak("Emergency shutdown initiated. Goodbye sir.")
            print("\n⚡ JARVIS force stopped.")
            sys.exit(0)


if __name__ == "__main__":
    main()