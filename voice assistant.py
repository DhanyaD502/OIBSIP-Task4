import tkinter as tk
from tkinter import ttk, scrolledtext, simpledialog
import datetime
import webbrowser
import os
import random
import threading
import subprocess


class VoiceAssistantGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🤖 VOICE ASSISTANT")
        self.root.geometry("900x800")
        self.root.configure(bg='#f8fafc')

        self.last_message = ""
        self.create_widgets()
        self.test_speech_on_start()

    def speak(self, text):
        print(f"🔊 SPEAKING: {text}")
        self.last_message = text
        self.add_message("🤖", text)

        def powershell_speak():
            try:
                subprocess.run([
                    "powershell", "-Command",
                    f"Add-Type -AssemblyName System.Speech; $speak=New-Object System.Speech.Synthesis.SpeechSynthesizer; $speak.Speak('{text}')"
                ], check=True, capture_output=True)
                print("✅ SPEECH SUCCESS!")
            except:
                print("Speech fallback")

        threading.Thread(target=powershell_speak, daemon=True).start()

    def test_speech_on_start(self):
        self.root.after(1000, lambda: self.speak("Voice assistant ready Dhanya! Click any button!"))

    def repeat_last(self):
        if self.last_message:
            self.speak(f"Repeating: {self.last_message}")
        else:
            self.add_message("⚠️", "No message to repeat")

    def create_widgets(self):
        header = tk.Frame(self.root, bg='#3b82f6', height=90)
        header.pack(fill='x', pady=(0, 25))
        header.pack_propagate(False)

        tk.Label(header, text="🤖 VOICE ASSISTANT - LIGHT MODE ✨",
                 font=('Arial', 22, 'bold'), bg='#3b82f6', fg='white').pack()
        tk.Label(header, text="💥 ALL BUTTONS SPEAK INSTANTLY!",
                 font=('Arial', 12), bg='#3b82f6', fg='#dbeafe').pack(pady=(0, 10))

        main_frame = tk.Frame(self.root, bg='#f8fafc')
        main_frame.pack(fill='both', expand=True, padx=25)

        left_panel = tk.Frame(main_frame, bg='#e0f2fe', width=320, relief='ridge', bd=2)
        left_panel.pack(side='left', fill='y', padx=(0, 20))
        left_panel.pack_propagate(False)

        btn_frame = tk.Frame(left_panel, bg='#e0f2fe')
        btn_frame.pack(pady=30, padx=20, fill='both', expand=True)

        buttons = [
            ("⏰ SAY TIME", self.tell_time, '#3b82f6'),
            ("📅 SAY DATE", self.tell_date, '#10b981'),
            ("😂 SAY JOKE", self.tell_joke, '#f59e0b'),
            ("🔄 REPEAT LAST", self.repeat_last, '#ef4444'),
            ("📝 NOTEPAD", self.open_notepad, '#8b5cf6'),
            ("🌐 BROWSER", self.open_browser, '#06b6d4'),
            ("🎵 MUSIC", self.open_music, '#ec4899')
        ]

        for text, command, color in buttons:
            btn = tk.Button(btn_frame, text=text, bg=color, fg='white',
                            font=('Arial', 12, 'bold'), command=command,
                            relief='flat', pady=12, height=2)
            btn.pack(fill='x', pady=6)

        chat_frame = tk.Frame(main_frame, bg='#ffffff', relief='ridge', bd=2)
        chat_frame.pack(side='right', fill='both', expand=True)

        tk.Label(chat_frame, text="💬 CONVERSATION LOG",
                 font=('Arial', 16, 'bold'), bg='#ffffff', fg='#1e40af').pack(pady=20)

        self.chat_display = scrolledtext.ScrolledText(chat_frame, state='disabled',
                                                      font=('Consolas', 11),
                                                      bg='#f8fafc', fg='#1e293b',
                                                      insertbackground='#3b82f6')
        self.chat_display.pack(padx=25, pady=(0, 25), fill='both', expand=True)

        input_frame = tk.Frame(chat_frame, bg='#ffffff')
        input_frame.pack(fill='x', padx=25, pady=(0, 25))

        self.command_entry = tk.Entry(input_frame, font=('Arial', 14),
                                      bg='#ffffff', fg='#1e293b', relief='solid', bd=1,
                                      insertbackground='#3b82f6')
        self.command_entry.pack(side='left', fill='both', expand=True, padx=(0, 15), ipady=12)
        self.command_entry.bind('<Return>', lambda e: self.execute_command())

        tk.Button(input_frame, text="🔊 SPEAK", bg='#10b981', fg='white',
                  font=('Arial', 12, 'bold'), command=self.execute_command).pack(side='right')

    def add_message(self, speaker, text):
        self.chat_display.config(state='normal')
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        self.chat_display.insert(tk.END, f"[{timestamp}] {speaker}: {text}\n\n")
        self.chat_display.config(state='disabled')
        self.chat_display.see(tk.END)

    def execute_command(self):
        cmd = self.command_entry.get().strip()
        if not cmd: return

        self.add_message("👤", cmd)
        self.command_entry.delete(0, tk.END)

        cmd_lower = cmd.lower()

        # NEW: Greeting responses
        if any(greeting in cmd_lower for greeting in ["hey", "hello", "hi"]):
            self.speak("Hello Dhanya! How can I help you today?")
            return

        if "time" in cmd_lower:
            self.tell_time()
        elif "date" in cmd_lower:
            self.tell_date()
        elif "joke" in cmd_lower:
            self.tell_joke()
        elif "notepad" in cmd_lower:
            self.open_notepad()
        elif "browser" in cmd_lower:
            self.open_browser()
        elif "music" in cmd_lower:
            self.open_music()
        else:
            self.speak("Try: hey, hello, time, date, joke, notepad, browser, music")

    def tell_time(self):
        now = datetime.datetime.now()
        time_str = now.strftime("%I:%M %p")
        self.speak(f"Current time is {time_str}")

    def tell_date(self):
        now = datetime.datetime.now()
        date_str = now.strftime("%A, %B %d, %Y")
        self.speak(f"Today is {date_str}")

    def tell_joke(self):
        jokes = [
            "Why programmers love dark mode? Because light attracts bugs!",
            "Python programmers prefer circles of trust!",
            "Debugging is like being a detective in a crime movie!"
        ]
        self.speak(random.choice(jokes))

    def open_notepad(self):
        try:
            os.system("notepad")
            self.speak("Opening Notepad!")
        except:
            self.speak("Notepad opening failed")

    def open_browser(self):
        webbrowser.open("https://www.google.com")
        self.speak("Opening Google browser!")

    def open_music(self):
        try:
            os.system("explorer.exe /select,music")
            self.speak("Opening music folder!")
        except:
            webbrowser.open("https://www.youtube.com")
            self.speak("Opening YouTube music!")

    def run(self):
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()

    def on_closing(self):
        self.speak("Goodbye Dhanya!")
        self.root.destroy()


if __name__ == "__main__":
    app = VoiceAssistantGUI()
    app.run()
