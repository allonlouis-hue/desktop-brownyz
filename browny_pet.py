# בראוני - חיית מחמד קטנה על המסך 🐶
# הרצה: python browny_pet.py   (צריך Python 3 מהאתר python.org)
# לזיהוי קול (אופציונלי): pip install SpeechRecognition pyaudio
import tkinter as tk
import webbrowser, urllib.parse, threading

root = tk.Tk()
root.title("בראוני")
root.attributes("-topmost", True)          # תמיד מעל כל החלונות
root.geometry("260x300+40+40")             # חלון קטן בפינה
root.configure(bg="#101418")

# גרירה של החלון
def drag(e):
    root.geometry(f"+{e.x_root-130}+{e.y_root-20}")
title = tk.Label(root, text="🐶 בראוני", font=("Arial", 20, "bold"), bg="#101418", fg="#f5c542")
title.pack(pady=8)
title.bind("<B1-Motion>", drag)

status = tk.Label(root, text="מה לחפש לך?", bg="#101418", fg="#aaaaaa", wraplength=240)
status.pack()

entry = tk.Entry(root, font=("Arial", 13), justify="center")
entry.pack(pady=8, padx=10, fill="x")

def act(raw):
    q = raw.replace("היי בראוני","").replace("בראוני","").strip()
    video = any(w in q for w in ["סרטון","וידאו","יוטיוב"])
    for w in ["מצא לי","חפש לי","חפש","מצא","סרטון על","סרטון","וידאו על","מידע על"]:
        q = q.replace(w,"")
    q = q.strip() or raw
    status.config(text="מחפש: " + q)
    url = ("https://www.youtube.com/results?search_query=" if video
           else "https://www.google.com/search?q=") + urllib.parse.quote(q)
    webbrowser.open(url)

tk.Button(root, text="🔍 חפש", font=("Arial", 13, "bold"), bg="#f5c542",
          command=lambda: act(entry.get())).pack(pady=2)
entry.bind("<Return>", lambda e: act(entry.get()))

def listen():
    try:
        import speech_recognition as sr
    except ImportError:
        status.config(text="לזיהוי קול התקן: pip install SpeechRecognition pyaudio")
        return
    def run():
        r = sr.Recognizer()
        try:
            with sr.Microphone() as mic:
                root.after(0, lambda: status.config(text="מקשיב... 👂"))
                audio = r.listen(mic, timeout=6)
            text = r.recognize_google(audio, language="he-IL")
            root.after(0, lambda: act(text))
        except Exception:
            root.after(0, lambda: status.config(text="לא שמעתי, נסה שוב 🎤"))
    threading.Thread(target=run, daemon=True).start()

tk.Button(root, text="🎤 דבר אליי", font=("Arial", 13, "bold"), bg="#2a333f", fg="white",
          command=listen).pack(pady=6)
tk.Button(root, text="✕ סגור", bg="#101418", fg="#888888", command=root.destroy).pack()

root.mainloop()
