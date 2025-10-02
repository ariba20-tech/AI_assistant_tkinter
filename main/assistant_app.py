import os
from dotenv import load_dotenv
from openai import OpenAI
import tkinter as tk
from tkinter import scrolledtext, font

# -------------------- Load OpenAI Key --------------------
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found. Check your .env file.")
client = OpenAI(api_key=api_key)

# -------------------- AI Chat Function --------------------
def ask_assistant(prompt):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {e}"

# -------------------- GUI Functions --------------------
def send_message():
    user_msg = user_input.get("1.0", tk.END).strip()
    if not user_msg:
        return

    insert_message(f"You: {user_msg}", "user")
    user_input.delete("1.0", tk.END)

    assistant_reply = ask_assistant(user_msg)
    insert_message(f"Assistant: {assistant_reply}", "assistant")

def insert_message(message, sender):
    chat_window.config(state='normal')
    chat_window.insert(tk.END, message + "\n\n", sender)
    chat_window.config(state='disabled')
    chat_window.see(tk.END)

# -------------------- Tkinter GUI --------------------
root = tk.Tk()
root.title("AI Assistant")
root.geometry("600x600")
root.configure(bg="#f2f2f2")

# Chat window
chat_window = scrolledtext.ScrolledText(root, wrap=tk.WORD, state='disabled', bg="#ffffff", fg="#000000", font=("Helvetica", 12))
chat_window.tag_config("user", foreground="#ffffff", background="#4a90e2", justify="right")
chat_window.tag_config("assistant", foreground="#000000", background="#d3d3d3", justify="left")
chat_window.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# User input box
user_input = tk.Text(root, height=3, font=("Helvetica", 12))
user_input.pack(padx=10, pady=(0,10), fill=tk.X)
user_input.bind("<Return>", lambda event: (send_message(), "break"))

# Send button
send_button = tk.Button(root, text="Send", command=send_message, bg="#4a90e2", fg="#ffffff", font=("Helvetica", 12, "bold"), activebackground="#357ABD")
send_button.pack(pady=(0,10))

root.mainloop()
