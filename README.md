# Jarvis – AI Voice Assistant

## About the Project

Jarvis is a Python-based voice assistant designed to automate everyday tasks through voice commands. It can perform system operations, retrieve information from the internet, manage files, and provide useful updates using various Python libraries and APIs.

## Features

- Voice recognition and voice responses
- Current time, date, and day updates
- Weather information
- Latest news updates
- Battery status monitoring
- CPU and RAM usage monitoring
- Internet connectivity checking
- System volume control
- Screenshot capture
- Open Windows applications
- Open websites through voice commands
- Google and YouTube searches
- Wikipedia information search
- File searching and opening
- Storage monitoring
- Music playback

## Technologies Used

- Python 3.12
- SpeechRecognition
- PyAudio
- Requests
- PyAutoGUI
- PyCaw
- Psutil
- Wikipedia API
- NewsAPI
- Open-Meteo API
- Python-dotenv
- Windows PowerShell

## Installation

1. Clone this repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate to the project folder:
   ```bash
   cd Mega-project-1
   ```

3. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```

4. Activate the virtual environment:
   ```powershell
   .venv\Scripts\Activate.ps1
   ```

5. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

   ## API Configuration

Jarvis uses external APIs for news, weather, and AI-related functionality.

1. Create a `.env` file in the project folder.

2. Add your API keys:

   ```env
   NEWS_API_KEY=your_newsapi_key
   OPENAI_API_KEY=your_openai_api_key
   ```

3. Replace the placeholder values with your actual API keys.

**Important:** Never upload your `.env` file or expose your API keys on GitHub.

## How to Run

1. Make sure your virtual environment is activated.
2. Run the following command:

   ```bash
   python main.py
   ```

3. Wait for Jarvis to initialize and start giving voice commands.

## Author

**Rinkaj Singh**

AI & Data Science Student

GitHub: https://github.com/rinkajsingh371