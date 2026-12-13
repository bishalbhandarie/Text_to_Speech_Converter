from tkinter import *
from tkinter import messagebox
from gtts import gTTS
import random

root = Tk()
root.title("Text to Speech Converter")
root.geometry("400x200")
root.maxsize(400,200)
root.minsize(400,200)

root.iconbitmap("tts.ico")
def convert():
    text = user_input.get("1.0", END).strip()
    if (text == ""):
        messagebox.showwarning("Error", "Enter Some Text.", parent = root)   
    else:
        tts = gTTS(text = text, lang="en")    
        tts.save(f"voice{random.randint(1, 9999999999)}.mp3")
        messagebox.showinfo("Successful", "Audio generated successfully.")
   

user_input = Text(root, width=70, height=4, border=5)
user_input.pack(padx=42, pady=20)

convert_button = Button(root, text="Convert", command=convert)
convert_button.pack(padx=90, pady=12)

root.mainloop()