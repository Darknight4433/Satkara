# ...existing code...
import os
import webbrowser
import subprocess
import shlex
from typing import Optional

from utils.utilis import speak  # uses your speak() implementation

class CommandRouter:
    def __init__(self):
        # simple mapping for open_application on Windows
        self.app_map = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "calc": "calc.exe",
            "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            "edge": r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        }

    def route_command(self, command: Optional[str]):
        """Route the command to the appropriate handler. Defensive: ignores None/empty."""
        if not command:
            return

        command = str(command).strip().lower()
        if not command:
            return

        try:
            if "open" in command:
                self.open_application(command)
            elif "search" in command or "google" in command or "look up" in command:
                self.search_web(command)
            elif "play" in command:
                self.play_music(command)
            elif "report" in command:
                self.generate_system_report(command)
            else:
                self.handle_unknown_command(command)
        except Exception as e:
            print(f"[CommandRouter] Error routing command: {e}")
            speak("Sorry, I couldn't process that command.")

    def open_application(self, command: str):
        """Open an application based on the command."""
        try:
            # Extract app name after 'open'
            app_name = command.split("open", 1)[-1].strip()
            # prefer mapped executable
            exe = None
            for key in self.app_map:
                if key in app_name:
                    exe = self.app_map[key]
                    break

            if exe:
                # If exe looks like a path and exists, start it; otherwise try to start by name.
                if os.path.isabs(exe) and os.path.exists(exe):
                    subprocess.Popen([exe])
                else:
                    subprocess.Popen([exe], shell=True)
                speak(f"Opening {app_name}")
                print(f"[CommandRouter] Opened {exe}")
                return

            # fallback: try to open as URL or file
            if app_name.startswith("http") or "." in app_name:
                url = app_name if app_name.startswith("http") else f"https://{app_name}"
                webbrowser.open(url)
                speak(f"Opening {url}")
                return

            # final fallback: try os.startfile (Windows)
            try:
                os.startfile(app_name)
                speak(f"Opening {app_name}")
            except Exception:
                speak(f"Sorry, I couldn't open {app_name}.")
        except Exception as e:
            print(f"[CommandRouter] open_application error: {e}")
            speak("Failed to open application.")

    def search_web(self, command: str):
        """Search the web based on the command (opens default browser)."""
        try:
            # remove trigger words and build query
            query = command
            for token in ("search for", "search", "google", "look up"):
                query = query.replace(token, "")
            query = query.strip()
            if not query:
                speak("What should I search for?")
                return
            url = "https://www.google.com/search?q=" + "+".join(shlex.split(query))
            webbrowser.open(url)
            speak(f"Searching the web for {query}")
            print(f"[CommandRouter] Search: {url}")
        except Exception as e:
            print(f"[CommandRouter] search_web error: {e}")
            speak("Search failed.")

    def play_music(self, command: str):
        """Play music or open a streaming search for the requested track."""
        try:
            song = command.split("play", 1)[-1].strip()
            if not song:
                speak("Which song should I play?")
                return
            # Try to open YouTube search for the song
            query = "+".join(shlex.split(song))
            url = f"https://www.youtube.com/results?search_query={query}"
            webbrowser.open(url)
            speak(f"Playing {song} on YouTube")
            print(f"[CommandRouter] Play music URL: {url}")
        except Exception as e:
            print(f"[CommandRouter] play_music error: {e}")
            speak("Couldn't play music.")

    def generate_system_report(self, command: str):
        """Generate a simple system report (placeholder)."""
        try:
            # lightweight placeholder; extend with psutil or your utils as needed
            speak("Generating system report.")
            print("[CommandRouter] System report requested.")
            # Example: you can import and call utilities here
            # from utils.utilis import get_all_system_info
            # info = get_all_system_info()
            # print(info)
        except Exception as e:
            print(f"[CommandRouter] generate_system_report error: {e}")
            speak("Failed to generate report.")

    def handle_unknown_command(self, command: str):
        """Handle unknown commands."""
        print(f"Unknown command: {command}. Please try again.")
        speak("Sorry, I didn't understand that command.")
# ...existing code...