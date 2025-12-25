# AI NOVA - Personal Voice Assistant

AI NOVA is a Python-based personal voice assistant that uses the Google Gemini API for intelligent responses, `speech_recognition` for voice input, and `pyttsx3` for voice output. It activates upon hearing the wake word "Nova" and can handle basic commands, as well as respond to general queries using Gemini AI.

## Features

*   **Voice Input:** Listens for your commands through the microphone.
*   **Speech-to-Text:** Converts spoken words into text using Google Speech Recognition.
*   **Wake Word Activation:** Responds only after hearing "Nova".
*   **Text-to-Speech:** Speaks back responses in a natural-sounding voice.
*   **Intelligent Responses:** Uses the Google Gemini API to answer questions and provide information.
*   **Basic Commands:**
    *   "tell time": States the current time.
    *   "tell date": States the current date.
    *   "open Google": Opens Google in your default web browser.
    *   "open YouTube": Opens YouTube in your default web browser.
    *   "exit" / "stop assistant": Shuts down AI NOVA.
*   **Error Handling:** Gracefully handles microphone and API-related issues.

## Requirements

*   Python 3.7+
*   A microphone
*   Internet connection (for Google Speech Recognition and Gemini API)
*   A Google Gemini API key

## Setup Instructions

Follow these steps to get AI NOVA up and running on your Windows machine.

### Step 1: Clone the Repository (if applicable)

If you downloaded the files, skip this step. Otherwise, clone the project repository:

```bash
git clone <repository_url> # Replace <repository_url> with the actual URL
cd personal_voice_assistant_project
```

### Step 2: Create a Virtual Environment (Recommended)

It's good practice to use a virtual environment to manage dependencies.

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

*   **On Windows:**
    ```bash
    .\venv\Scripts\activate
    ```

### Step 4: Install Dependencies

Install the required Python packages using `pip`:

```bash
pip install -r requirements.txt
```

### Step 5: Obtain a Google Gemini API Key

1.  Go to the [Google AI Studio](https://aistudio.google.com/app/apikey) website.
2.  If you don't have an API key, create one.
3.  Copy your generated API key.

### Step 6: Set Your Gemini API Key as an Environment Variable

AI NOVA requires your Gemini API key to be set as an environment variable named `GEMINI_API_KEY`.

#### For Windows (Command Prompt):

To set it temporarily for the current session:

```bash
set GEMINI_API_KEY="YOUR_API_KEY_HERE"
```

To set it permanently:

1.  Open **System Properties** (Press `Win + R`, type `sysdm.cpl`, and press Enter).
2.  Go to the **Advanced** tab.
3.  Click on **Environment Variables...**.
4.  Under "User variables for <Your Username>", click **New...**.
5.  For "Variable name", enter `GEMINI_API_KEY`.
6.  For "Variable value", paste your Gemini API key.
7.  Click **OK** on all dialog boxes to save the changes.
8.  **Restart your Command Prompt or PowerShell** for the changes to take effect.

#### For Windows (PowerShell):

To set it temporarily for the current session:

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY_HERE"
```

To set it permanently (requires administrative privileges and modifies your profile script):

```powershell
[System.Environment]::SetEnvironmentVariable('GEMINI_API_KEY', 'YOUR_API_KEY_HERE', 'User')
```

### Step 7: Install PyAudio (Important for `SpeechRecognition`)

`SpeechRecognition` often requires `PyAudio` for microphone input. Installation can be a bit tricky on Windows.

1.  **Download PyAudio Wheel:**
    Visit [Unofficial Windows Binaries for Python Extension Packages](https://www.lfd.uci.edu/~gohlke/pythonlibs/) by Christoph Gohlke.
    Search for `PyAudio`. Download the `.whl` file that matches your Python version and system architecture (e.g., `PyAudio‑0.2.11‑cp310‑cp310‑win_amd64.whl` for Python 3.10 64-bit).

2.  **Install the Wheel File:**
    Navigate to the directory where you downloaded the `.whl` file in your activated virtual environment and install it using pip:

    ```bash
    pip install <path_to_downloaded_wheel_file>
    # Example: pip install C:\Users\YourUser\Downloads\PyAudio-0.2.11-cp310-cp310-win_amd64.whl
    ```

    If you face issues, ensure you've activated your virtual environment and downloaded the correct wheel file for your Python version.

## How to Run AI NOVA

Once all setup steps are complete, you can run the assistant:

1.  **Activate your virtual environment** (if not already active).
2.  **Navigate to the project directory** where `nova.py` is located.
3.  Run the script:

    ```bash
    python nova.py
    ```

AI NOVA will activate and start listening for the wake word "Nova". Speak "Nova" to get its attention, then give your command.

## Troubleshooting

*   **`GEMINI_API_KEY not found` error:** Ensure you've correctly set the `GEMINI_API_KEY` environment variable and restarted your terminal.
*   **`PyAudio` errors:** Re-check the PyAudio installation steps. Make sure you downloaded the correct `.whl` file for your Python version and installed it within your virtual environment.
*   **`UnknownValueError` / `RequestError`:** These often indicate issues with microphone input or internet connectivity. Ensure your microphone is working and you have a stable internet connection.
*   **No sound from AI NOVA:** Check your system's sound settings and ensure the volume is up. `pyttsx3` uses your system's default text-to-speech engine.

Enjoy your personal AI assistant!
