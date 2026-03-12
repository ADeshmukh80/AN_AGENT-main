import tkinter as tk
import time
import threading
from ai_logic import process_input

def launch_ui():
    def insert_message(sender, message, color, align="left"):
        chat_frame = tk.Frame(chat_log, bg=chat_log["bg"], padx=5, pady=5)
        bubble = tk.Label(
            chat_frame,
            text=message,
            bg=color,
            fg="white",
            font=("Segoe UI", 11),
            wraplength=400,
            justify="left" if align == "left" else "right",
            padx=10,
            pady=5,
            bd=0,
            relief=tk.FLAT,
        )
        bubble.pack(anchor="w" if align == "left" else "e")
        chat_log.window_create(tk.END, window=chat_frame)
        chat_log.insert(tk.END, "\n")

    def show_typing():
        typing_label = tk.Label(chat_log, text="AN is typing...", fg="teal", bg=chat_log["bg"], font=("Segoe UI", 11, "italic"))
        chat_log.window_create(tk.END, window=typing_label)
        chat_log.insert(tk.END, "\n")
        chat_log.yview(tk.END)
        return typing_label

    def remove_typing(label):
        label.destroy()

    def handle_response(user_input):
        typing_label = show_typing()
        time.sleep(1)  # Simulate typing delay
        response = process_input(user_input)
        remove_typing(typing_label)
        insert_message("AN", response, color="#008080", align="left")
        chat_log.config(state=tk.DISABLED)
        chat_log.yview(tk.END)

    def on_enter(event=None):
        user_input = entry.get()
        if not user_input.strip():
            return
        chat_log.config(state=tk.NORMAL)
        insert_message("You", user_input, color="#444", align="right")
        entry.delete(0, tk.END)
        threading.Thread(target=handle_response, args=(user_input,), daemon=True).start()

    root = tk.Tk()
    root.title("AN - Local AI Assistant")
    root.geometry("600x500")
    root.configure(bg="#1e1e1e")

    title = tk.Label(root, text="🤖 AN Assistant", font=("Segoe UI", 18, "bold"), bg="#1e1e1e", fg="teal")
    title.pack(pady=(10, 0))

    chat_log = tk.Text(root, bg="#2d2d2d", fg="white", font=("Segoe UI", 12), state=tk.DISABLED, wrap=tk.WORD)
    chat_log.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
    chat_log.config(state=tk.NORMAL)
    insert_message("AN", "Ask anything...", color="#008080", align="left")
    chat_log.config(state=tk.DISABLED)

    entry = tk.Entry(root, bg="#3c3f41", fg="white", font=("Segoe UI", 12))
    entry.insert(0, "Ask anything...")
    entry.pack(padx=10, pady=(0, 10), fill=tk.X)
    entry.bind("<Return>", on_enter)

    entry.focus()
    root.mainloop()