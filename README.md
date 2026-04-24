# 🎙️ GenAI Powered Meeting Assistant

This project is an AI-powered voice assistant that converts speech into text, processes it using a Large Language Model (LLM), and generates intelligent responses. It also supports speech synthesis to return audio responses.

---

## 🚀 Features

- 🎤 Speech-to-Text using IBM Watson Speech-to-Text / Whisper
- 🧠 AI response generation using LLM (Watsonx / LLaMA model)
- 🔊 Text-to-Speech conversion using IBM Watson TTS
- 🌐 Simple web interface using Flask / Gradio
- 🤖 End-to-end voice-based AI assistant

---

## 🛠️ Tech Stack

- Python
- Flask
- Gradio
- Transformers (Hugging Face)
- IBM Watson AI Services
- LangChain
- OpenAI Whisper

---

## 📁 Project Structure

- `server.py` → Flask backend API
- `worker.py` → AI processing functions (STT, LLM, TTS)
- `speech_analyzer.py` → Gradio voice interface
- `templates/` → Frontend files (if used)

---

## ⚙️ How It Works

1. User uploads or speaks audio input  
2. Speech is converted to text (Speech-to-Text)  
3. Text is processed by LLM for intelligent response  
4. Response is converted back to speech (Text-to-Speech)  
5. Output is shown as text/audio

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
python3 server.py
