# Voice-Based Email Assistant (NLP Project)

## 📌 Overview
An NLP-powered assistant that allows users to **compose, send, and read emails** using voice commands.  
Built with Python, SpeechRecognition, and pyttsx3 for accessibility and automation.  

## ⚙️ Features
- Speech-to-Text (voice commands with Google API)
- Text-to-Speech responses
- Send emails using SMTP
- Read unread emails using IMAP
- Simple contact management

## 🚀 How to Run
```bash
git clone https://github.com/yourusername/voice-email-assistant-nlp.git
cd voice-email-assistant-nlp
pip install -r requirements.txt
cp .env.example .env   # Add your email + app password
python main.py
```

## 🛠️ Tech Stack
Python, SpeechRecognition, pyttsx3, smtplib, imaplib, dotenv
