import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests
import datetime
import psutil
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from comtypes import CLSCTX_ALL
from ctypes import cast, POINTER
import pyautogui
from urllib.parse import quote
# Wikipedia Search
import wikipedia
import os
from dotenv import load_dotenv
load_dotenv()

devices = AudioUtilities.GetSpeakers()
volume = devices.EndpointVolume

# ==========================================
# OPENAI INTEGRATION (TEMPORARILY DISABLED)
# Reason: Requires API credits / billing.
# Enable again when OpenAI credits are available.
# ==========================================

# from openai import OpenAI

# ==========================================
# gTTS INTEGRATION (TEMPORARILY DISABLED)
# Reason: Requires internet connectivity and
# depends on Google's online text-to-speech service.
# Replaced with pyttsx3 (free and offline).
# ==========================================

# from openai import OpenAI
# from gtts import gTTS
# import pygame
# import os

recognizer = sr.Recognizer()
engine = pyttsx3.init('sapi5')
newsapi = os.getenv("NEWS_API_KEY")

voice_engine = pyttsx3.init('sapi5')
voice_engine.setProperty('rate', 170)
voice_engine.setProperty('volume', 1.0)

import subprocess

def speak(text):
    print("Jarvis speaking:", text)

    safe_text = text.replace("'", "''")

    subprocess.run([
        "powershell",
        "-Command",
        "Add-Type -AssemblyName System.Speech; "
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        f"$s.Speak('{safe_text}')"
    ])

# def speak(text):
#     tts = gTTS(text)
#     tts.save('temp.mp3')
#     pygame.mixer.init()
#     pygame.mixer.music.load("temp.mp3")
#     pygame.mixer.music.play()

#     while pygame.mixer.music.get_busy():
#         pygame.time.Clock().tick(10)

#     pygame.mixer.music.unload()
#     os.remove("temp.mp3")

# Jarvis, generate AI responses using OpenAI API
# def aiprocess(command):
#     client = OpenAI(api_key = os.getenv("OPENAI_API_KEY"),
#     )
# completion = client.chat.completions.create(
#     model="gpt-4o-mini",
#     messages=[
#         {
#             "role": "system",
#             "content": "You are a virtual assistant named Jarvis, skilled in general tasks like Alexa and Google Assistant. Give short responses."
#         },
#         {
#             "role": "user",
#             "content": command
#         }
#     ]
# )

# return completion.choices[0].message.content


def processCommand(c):
    # Jarvis open link
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")

    # jarvis play music
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibrary.music[song]
        webbrowser.open(link)

    # jarvis, what is the time
    elif "time" in c.lower():
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {current_time}")

    # Jarvis, what is today's date
    elif "date" in c.lower() or "day" in c.lower():
        today = datetime.datetime.now().strftime("%A, %d %B %Y")
        speak(f"Today is {today}")
         
    # Jarvis, weather in [city]
    elif "weather in" in c.lower():

        # Extract city name
        city = c.lower().replace("weather in", "").strip()
        city = city.title() 

        try:
            # Connect to Open-Meteo Geocoding API
            r = requests.get(
                "https://geocoding-api.open-meteo.com/v1/search",
                params={
                    "name": city,
                    "count": 1,
                    "language": "en",
                    "format": "json"
                },
                timeout=10
            )

            # Convert API response into Python dictionary
            r.raise_for_status()
            data = r.json()

            if data.get("results"):
                location = data["results"][0]

                latitude = location["latitude"]
                longitude = location["longitude"]

                # Fetch weather information
                weather_response = requests.get(
                    "https://api.open-meteo.com/v1/forecast",
                    params={
                        "latitude": latitude,
                        "longitude": longitude,
                        "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m"
                    },
                    timeout=10
                )

                weather_response.raise_for_status()
                weather_data = weather_response.json()
                current = weather_data["current"]

                temperature = current["temperature_2m"]
                humidity = current["relative_humidity_2m"]
                weather_code = current["weather_code"]
                wind = current["wind_speed_10m"]
                weather_codes = {
                    0: "Clear sky",
                    1: "Mainly clear",
                    2: "Partly cloudy",
                    3: "Overcast",
                    45: "Foggy",
                    48: "Foggy",
                    51: "Light drizzle",
                    53: "Drizzle",
                    55: "Heavy drizzle",
                    61: "Light rain",
                    63: "Moderate rain",
                    65: "Heavy rain",
                    71: "Light snow",
                    73: "Snow",
                    75: "Heavy snow",
                    80: "Rain showers",
                    81: "Moderate rain showers",
                    82: "Heavy rain showers",
                    95: "Thunderstorm",
                    96: "Thunderstorm with hail",
                    99: "Thunderstorm with heavy hail"
                }

                condition = weather_codes.get(weather_code, "Unknown conditions")

                speak(
                    f"Current weather in {city} is {condition}. "
                    f"Temperature is {temperature} degrees Celsius. "
                    f"Humidity is {humidity} percent. "
                    f"Wind speed is {wind} kilometers per hour.")

            else:
                speak("Sorry, I could not find that city.")

        except requests.exceptions.RequestException:
            speak("Sorry, I am unable to connect to the weather service.")

        except (KeyError, IndexError, TypeError):
            speak("Sorry, I could not process the weather information.")

    # Jarvis, Battery status
    elif "battery" in c.lower():
        battery = psutil.sensors_battery()

        if battery is not None:
            percentage = battery.percent
            is_charging = battery.power_plugged

            if is_charging:
                status = "plugged in"
            else:
                status = "running on battery"

            speak(
                f"Your laptop battery is at {percentage} percent. "
                f"Your laptop is currently {status}."
            )

        else:
            speak("Sorry, I could not retrieve the battery information.")

    # Jarvis, find [filename]
    elif "find" in c.lower():

        search_command = c.lower().replace("find", "", 1).strip()
        search_name, folder = search_command.split(" in ", 1)
        folder_path = os.path.join(os.path.expanduser("~"), folder.strip())

        if folder.lower() == "desktop":
            folder_path = os.path.join(os.path.expanduser("~"), "OneDrive", "Desktop")

        print("Searching inside:", folder_path)
        if not os.path.isdir(folder_path):
            speak(f"The folder {folder} does not exist.")
            return
        
        print("Searching for:", search_name)

        found = False

        for root, dirs, files in os.walk(folder_path):

            for file in files:

                name, extension = os.path.splitext(file)

                if name.lower() == search_name:

                    found = True
                    file_path = os.path.join(root, file)

                    speak(f"Opening {file}")
                    os.startfile(file_path)
                    break

            if found:
                break

        if not found:
            speak(f"Sorry, I couldn't find {search_name} in {folder}.")

    # Jarvis, check disk usage
    elif "disk usage" in c.lower():
        disk = psutil.disk_usage("C:\\")

        speak(
            f"Total storage is {disk.total / (1024 ** 3):.2f} GB. "
            f"Used storage is {disk.used / (1024 ** 3):.2f} GB. "
            f"Free storage is {disk.free / (1024 ** 3):.2f} GB. "
            f"Storage usage is {disk.percent} percent."
        )

    # Jarvis, check all drive usage
    elif "all drive usage" in c.lower():

        for partition in psutil.disk_partitions():

            try:
                disk = psutil.disk_usage(partition.mountpoint)

                speak(
                    f"Drive {partition.device}. "
                    f"Total storage is {disk.total / (1024 ** 3):.2f} GB. "
                    f"Used storage is {disk.used / (1024 ** 3):.2f} GB. "
                    f"Free storage is {disk.free / (1024 ** 3):.2f} GB."
                )

            except (PermissionError, OSError):
                continue

    # Jarvis, cpu usage
    elif "cpu usage" in c.lower():
        cpu = psutil.cpu_percent(interval=1)
        speak(f"Current CPU usage is {cpu} percent.")

    # Jarvis, RAM usage
    elif "ram usage" in c.lower():
        memory = psutil.virtual_memory()
        ram = memory.percent
        speak(f"Current RAM usage is {ram} percent.")

    # Jarvis, system status
    elif "system status" in c.lower():
        cpu = psutil.cpu_percent(interval=1)

        memory = psutil.virtual_memory()
        ram = memory.percent

        speak(
            f"Your CPU usage is {cpu} percent. "
            f"Your RAM usage is {ram} percent."
    )
        
    # Jarvis, internet status
    elif "internet status" in c.lower():
        try:
            requests.get("https://www.google.com", timeout=5)
            speak("Your internet connection is working.")

        except requests.ConnectionError:
            speak("Your internet connection is not available.")

        except requests.Timeout:
            speak("The internet connection is taking too long to respond.")

    # Jarvis, increase volume
    elif "increase volume" in c.lower():
        current_volume = volume.GetMasterVolumeLevelScalar()
        new_volume = min(current_volume + 0.1, 1.0)  
         # Increase volume by 10%, maximum limit 100%

        volume.SetMasterVolumeLevelScalar(new_volume, None)
        speak("Volume increased.")

    # Jarvis, decrease volume
    elif "decrease volume" in c.lower():
        current_volume = volume.GetMasterVolumeLevelScalar()
        new_volume = max(current_volume - 0.1, 0.0)
        # Decrease volume by 10%, minimum limit 0%

        volume.SetMasterVolumeLevelScalar(new_volume, None)
        speak("Volume decreased.")

    # Jarvis, mute volume
    elif "mute" in c.lower():
        volume.SetMute(1, None)
        speak("Volume muted.")

    # Jarvis, unmute volume
    elif "unmute" in c.lower():
        volume.SetMute(0, None)
        speak("Volume unmuted.")

    # Jarvis, take a screenshot
    elif "take a screenshot" in c.lower():
        screenshot = pyautogui.screenshot()
        screenshot.save("screenshot.png")
        speak("Screenshot captured successfully.")

    # Jarvis, open notepad
    elif "open notepad" in c.lower():
        subprocess.Popen("notepad.exe")
        speak("Opening Notepad.")

    # Jarvis, open calculator
    elif "open calculator" in c.lower():
        subprocess.Popen("calc.exe")
        speak("Opening Calculator.")

    # Jarvis, open chrome
    elif "open chrome" in c.lower():
        subprocess.Popen("start chrome", shell=True)
        speak("Opening Google Chrome.")

    # Jarvis, open VS Code
    elif "open vs code" in c.lower():
        subprocess.Popen("code", shell=True)
        speak("Opening Visual Studio Code.")

    # Jarvis, open file explorer
    elif "open file explorer" in c.lower():
        subprocess.Popen("explorer.exe")
        speak("Opening File Explorer.")

    # Jarvis, open task manager
    elif "open task manager" in c.lower():
        subprocess.Popen("taskmgr.exe")
        speak("Opening Task Manager.")

    # Jarvis, open paint
    elif "open paint" in c.lower():
        subprocess.Popen("mspaint.exe")
        speak("Opening Microsoft Paint.")

    # Jarvis, open settings
    elif "open settings" in c.lower():
        subprocess.Popen("start ms-settings:", shell=True)
        speak("Opening Windows Settings.")

    # Jarvis, open command prompt
    elif "open command prompt" in c.lower():
        subprocess.Popen("cmd.exe")
        speak("Opening Command Prompt.")

    # Jarvis, open powershell
    elif "open powershell" in c.lower():
        subprocess.Popen("powershell.exe")
        speak("Opening PowerShell.")

    # Jarvis, open camera
    elif "open camera" in c.lower():
        subprocess.Popen("start microsoft.windows.camera:", shell=True)
        speak("Opening Camera.")

    # Jarvis, open control panel
    elif "open control panel" in c.lower():
        subprocess.Popen("control.exe")
        speak("Opening Control Panel.")

    # Jarvis, open downloads
    elif "open downloads" in c.lower():
        subprocess.Popen("explorer.exe shell:Downloads")
        speak("Opening Downloads folder.")

    # Jarvis, search YouTube for [anything]
    elif "search youtube for" in c.lower():
        search_query = c.lower().replace("search youtube for", "").strip()
        search_url = "https://www.youtube.com/results?search_query=" + quote(search_query)
        webbrowser.open(search_url)
        speak(f"Searching YouTube for {search_query}.")

    # Jarvis, search for [anything]
    elif "search for" in c.lower():
        search_query = c.lower().replace("search for", "").strip()
        search_url = "https://www.google.com/search?q=" + quote(search_query)
        webbrowser.open(search_url)
        speak(f"Searching Google for {search_query}.")

    # Jarvis, Wikipedia search [anything]
    elif "wikipedia search" in c.lower():
        search_query = c.lower().replace("wikipedia search", "").strip()

        try:
            result = wikipedia.summary(search_query, sentences=2)
            speak(result)

        except wikipedia.exceptions.DisambiguationError:
            speak("There are multiple results. Please be more specific.")

        except wikipedia.exceptions.PageError:
            speak("Sorry, I could not find that topic.")

    # Jarvis news
    elif "news" in c.lower():
        r = requests.get(
            "https://newsapi.org/v2/everything",
            params={
                "q": "India",
                "language": "en",
                "sortBy": "publishedAt",
                "pageSize": 5,
                "apiKey": newsapi
            },
            timeout=10
        )

        if r.status_code == 200:
            data = r.json()
            articles = data.get('articles', [])
            print("API Response:", data)
            print("Total Results:", data.get('totalResults'))
            print("API Message:", data.get('message'))

            if articles:
                news_text = ". ".join(
                    article.get('title', '')
                    for article in articles[:5]
                    if article.get('title')
                )

                speak("Here are the latest news headlines. " + news_text)
            else:
                speak("Sorry, no news articles were found.")

        else:
            print("NewsAPI Error:", r.status_code, r.text)
            speak("Sorry, I could not fetch the news.")

    else:
        speak("Sorry, I cannot answer that question right now.")    

if __name__ == "__main__":
    speak("Initializing Jarvis...")

    with sr.Microphone() as source:
        print("Calibrating microphone...")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        while True:
            try:
                # Listen for the wake word
                print("Listening for Jarvis...")
                audio = recognizer.listen(
                    source,
                    timeout=None,
                    phrase_time_limit=1
                )

                word = recognizer.recognize_google(audio)

                if word.lower().strip() == "jarvis":
                    speak("Yes?")

                    # Listen for the command
                    print("Jarvis Active...")
                    audio = recognizer.listen(
                        source,
                        timeout=5,
                        phrase_time_limit=7
                    )

                    command = recognizer.recognize_google(audio)
                    processCommand(command)

            except sr.WaitTimeoutError:
                print("No command detected. Listening again...")

            except sr.UnknownValueError:
                print("Didn't catch that. Listening again...")
                continue

            except sr.RequestError:
                print("Speech recognition service is unavailable.")

            except Exception as e:
                print("Error:", e)