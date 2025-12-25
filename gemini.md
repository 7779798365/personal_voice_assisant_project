You are a senior Python AI engineer.

Build a complete personal voice assistant project named "AI NOVA" using Python and the Google Gemini API (not OpenAI).

Requirements:
- Use Python
- Use Gemini API for AI responses
- No OpenAI API usage
- Voice input using microphone (speech recognition)
- Voice output (text-to-speech)
- Wake word: "Hey Nova"
- Respond naturally like a human assistant

Features:
1. Listen to user voice commands
2. Convert speech to text
3. Send the text to Gemini API and get intelligent responses
4. Speak the response back using text-to-speech
5. Basic commands:
   - tell time
   - tell date
   - open Google
   - open YouTube
   - exit / stop assistant
6. If the command is not a system command, answer using Gemini AI

Technical Details:
- Use `speech_recognition` for speech-to-text
- Use `pyttsx3` for text-to-speech
- Use `google.generativeai` for Gemini API
- Clean, beginner-friendly code
- Add comments explaining each part
- Handle microphone and API errors gracefully

Project Structure:
- nova.py (main file)
- requirements.txt
- README.md (setup and run instructions)

Also include:
- Step-by-step setup instructions
- How to add Gemini API key using environment variables
- How to run the assistant

Output:
- Provide complete working Python code
- Do NOT omit any required imports
- Make it ready to run on Windows
