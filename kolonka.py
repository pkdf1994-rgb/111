import os, time, subprocess
from gtts import gTTS
from g4f.client import Client

client = Client()

def speak(t):
    print("Ирина:", t)
    if os.path.exists("ans.mp3"): os.remove("ans.mp3")
    gTTS(text=t, lang="ru").save("ans.mp3")
    subprocess.run(["mpv", "--no-video", "ans.mp3"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def play_music(query):
    subprocess.run(["pkill", "-f", "mpv"], stderr=subprocess.DEVNULL)
    speak("Ищу " + query)
    subprocess.Popen(["mpv", "--no-video", f"ytdl://ytsearch1:{query}"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def ask_ai(prompt):
    for m in ["gpt-4o-mini", "llama-3.3-70b", "deepseek-v3"]:
        try:
            r = client.chat.completions.create(model=m, messages=[{"role": "system", "content": "Ты голосовой помощник Ирина. Отвечай кратко на русском без смайликов."}, {"role": "user", "content": prompt}])
            txt = r.choices[0].message.content.strip()
            if txt: return txt
        except:
            continue
    return "Нейросети сейчас заняты, попробуйте позже."

speak("Привет! Я готова. Нажмите Enter.")

while True:
    input("\nНажмите Enter, чтобы сказать команду...")
    print("Слушаю...")
    try:
        res = subprocess.check_output(["termux-speech-to-text"]).decode("utf-8").strip()
    except Exception as e:
        print("Ошибка микрофона:", e)
        continue
    print("Вы:", res)
    if not res: continue
    q = res.lower()
    if any(w in q for w in ["стоп", "хватит", "выключи музыку", "пауза"]):
        subprocess.run(["pkill", "-f", "mpv"], stderr=subprocess.DEVNULL)
        speak("Выключила.")
    elif any(w in q for w in ["включи", "поставь", "музыку", "песню"]):
        song = q.replace("включи", "").replace("поставь", "").replace("песню", "").replace("музыку", "").strip()
        play_music(song if song else "популярная музыка")
    else:
        subprocess.run(["pkill", "-f", "mpv"], stderr=subprocess.DEVNULL)
        speak(ask_ai(res))

