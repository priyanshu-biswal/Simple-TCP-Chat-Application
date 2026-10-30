import tkinter as tk
from tkinter import scrolledtext

class ChatLayout:
    def __init__(self, root, title="Chat Window"):
        self.root = root
        self.root.title(title)
        self.root.geometry("400x500")

        self.chat_display = scrolledtext.ScrolledText(self.root, state='disabled', wrap=tk.WORD)
        self.chat_display.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        self.btn_frame = tk.Frame(self.root)
        self.btn_frame.pack(pady=5)

        self.receive_btn = tk.Button(self.btn_frame, text="Recieve")
        self.receive_btn.pack(pady=2)

        self.send_btn = tk.Button(self.btn_frame, text="Send")
        self.send_btn.pack(pady=2)

        self.msg_entry = tk.Entry(self.root)
        self.msg_entry.pack(padx=10, pady=5, fill=tk.X)

    def append_message(self, message):
        """Displays messages in the text area."""
        self.chat_display.config(state='normal')
        self.chat_display.insert(tk.END, message + "\n")
        self.chat_display.config(state='disabled')
        self.chat_display.yview(tk.END)

    def get_input(self):
        """Retrieves and clears input text."""
        msg = self.msg_entry.get().strip()
        self.msg_entry.delete(0, tk.END)
        return msg