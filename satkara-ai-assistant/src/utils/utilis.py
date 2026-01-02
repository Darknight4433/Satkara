import pyttsx3
import speech_recognition as sr
import json
import datetime
import requests
import psutil
import platform
import os

# --- Speak & Listen ---
engine = pyttsx3.init()
engine.setProperty("rate", 170)
engine.setProperty("volume", 1)

def speak(text: str):
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)
    try:
        query = recognizer.recognize_google(audio)
        print(f"User: {query}")
        return query.lower()
    except sr.UnknownValueError:
        print("Could not understand audio.")
        return None
    except sr.RequestError:
        print("Speech service error.")
        return None

# --- Schedule ---
def get_today_schedule(schedule_file="../schedule.json"):
    try:
        with open(schedule_file, "r") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    today = datetime.datetime.today().strftime("%A")
    return data.get(today, [])

# --- News ---
def get_top_headlines():
    try:
        url = "https://gnews.io/api/v4/top-headlines?category=general&lang=en&country=in&max=3&apikey=demo"
        data = requests.get(url, timeout=5).json()
        return [a["title"] for a in data.get("articles", [])[:3]] or ["No news available."]
    except Exception:
        return ["Couldn't fetch news."]

# --- Memory ---
MEMORY_FILE = "../data/memory.json"
os.makedirs("../data", exist_ok=True)

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return {}

def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)

def remember(key, value):
    memory = load_memory()
    memory[key] = value
    save_memory(memory)

def recall(key):
    memory = load_memory()
    return memory.get(key, None)

# --- System Info ---
def get_system_info():
    uname = platform.uname()
    return {
        "System": uname.system,
        "Node Name": uname.node,
        "Release": uname.release,
        "Version": uname.version,
        "Machine": uname.machine,
        "Processor": uname.processor,
    }

def get_cpu_usage():
    return psutil.cpu_percent(interval=1)

def get_memory_info():
    memory = psutil.virtual_memory()
    return {
        "Total Memory": memory.total,
        "Available Memory": memory.available,
        "Used Memory": memory.used,
        "Memory Usage Percentage": memory.percent,
    }

def get_battery_status():
    battery = psutil.sensors_battery()
    if battery:
        return {
            "Battery Percentage": battery.percent,
            "Is Charging": battery.power_plugged,
            "Time Left": battery.secsleft,
        }
    return "No battery information available."

def get_wifi_status():
    wifi_status = "Connected" if psutil.net_if_stats().get('Wi-Fi', {}).isup else "Disconnected"
    return wifi_status

def get_disk_usage():
    disk = psutil.disk_usage('/')
    return {
        "Total Disk Space": disk.total,
        "Used Disk Space": disk.used,
        "Free Disk Space": disk.free,
        "Disk Usage Percentage": disk.percent,
    }

def get_network_info():
    network = psutil.net_io_counters()
    return {
        "Total Bytes Sent": network.bytes_sent,
        "Total Bytes Received": network.bytes_recv,
        "Total Packets Sent": network.packets_sent,
        "Total Packets Received": network.packets_recv,
    }

def get_all_system_info():
    return {
        "System Info": get_system_info(),
        "CPU Usage": get_cpu_usage(),
        "Memory Info": get_memory_info(),
        "Battery Status": get_battery_status(),
        "WiFi Status": get_wifi_status(),
        "Disk Usage": get_disk_usage(),
        "Network Info": get_network_info(),
    }

# --- API Utils ---
def get_weather(city="Thiruvananthapuram"):
    try:
        lat, lon = 8.5241, 76.9366
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        data = requests.get(url, timeout=5).json()
        weather = data["current_weather"]
        return f"The weather in {city} is {weather['temperature']}°C with wind speed {weather['windspeed']} km/h."
    except Exception:
        return "Couldn't fetch weather right now."

def get_news():
    try:
        url = "https://gnews.io/api/v4/top-headlines?category=general&lang=en&country=in&max=3&apikey=demo"
        data = requests.get(url, timeout=5).json()
        return [a["title"] for a in data.get("articles", [])[:3]] or ["No news available."]
    except Exception:
        return ["Couldn't fetch news."]

def get_wikipedia_summary(query):
    try:
        url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{query}"
        data = requests.get(url, timeout=5).json()
        return data.get("extract", "No summary found.")
    except Exception:
        return "Couldn't fetch Wikipedia info."