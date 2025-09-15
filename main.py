# Voice-Based Email Assistant using NLP
# Main Python Script

import speech_recognition as sr
import pyttsx3
import smtplib
from email.message import EmailMessage
import imaplib
import email
from dotenv import load_dotenv
import os

# === LOAD ENV VARIABLES ===
load_dotenv()
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

# === PREDEFINED CONTACTS ===
CONTACTS = {
    "loki": "lokicharan3904@gmail.com"
}

# === INITIALIZE TTS ENGINE ===
engine = pyttsx3.init()

def speak(text):
    print(f"[Bot]: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        print(f"[User Said]: {text}")
        return text
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return None
    except sr.RequestError:
        speak("Could not connect to the speech service.")
        return None

def get_input(prompt):
    speak(prompt)
    result = None
    while not result:
        result = listen()
    return result

def send_email(to_email, subject, body):
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = to_email
    msg.set_content(body)

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)
        speak("Email has been sent successfully.")
    except Exception as e:
        print(f"Error sending email: {e}")
        speak("Sorry, I was unable to send the email.")

def parse_number(text):
    number_map = {
        "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
        "1": 1, "2": 2, "3": 3, "4": 4, "5": 5
    }
    for word in text.lower().split():
        if word in number_map:
            return number_map[word]
    return None

def read_unread_emails():
    try:
        mail = imaplib.IMAP4_SSL('imap.gmail.com')
        mail.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        mail.select("inbox")

        status, response = mail.search(None, 'UNSEEN')
        email_ids = response[0].split()

        if not email_ids:
            speak("You have no unread emails.")
            return

        speak(f"You have {len(email_ids)} unread emails.")
        for i, e_id in enumerate(email_ids[:5]):
            _, msg_data = mail.fetch(e_id, "(RFC822)")
            raw_email = msg_data[0][1]
            msg = email.message_from_bytes(raw_email)
            from_ = msg["From"]
            subject = msg["Subject"]
            speak(f"Email {i+1}: From {from_}, Subject: {subject}")

        index_input = get_input("Say the number of the email you want me to read.")
        email_index = parse_number(index_input)

        if email_index is not None:
            index = email_index - 1
            if 0 <= index < len(email_ids):
                _, msg_data = mail.fetch(email_ids[index], "(RFC822)")
                raw_email = msg_data[0][1]
                msg = email.message_from_bytes(raw_email)

                for part in msg.walk():
                    if part.get_content_type() == "text/plain":
                        body = part.get_payload(decode=True).decode()
                        speak("Reading email content.")
                        speak(body[:300])  # Limit to first 300 characters
                        break
            else:
                speak("Invalid email number.")
        else:
            speak("Sorry, I didn't catch the number.")
    except Exception as e:
        print(f"Error: {e}")
        speak("Something went wrong while reading emails.")

def compose_email():
    speak("Let's compose your email.")
    name_input = get_input("Who do you want to send the email to? Please say their name.")
    name_key = name_input.lower().strip()

    if name_key in CONTACTS:
        to_email = CONTACTS[name_key]
        speak(f"Sending to {name_key}")
    else:
        speak(f"I couldn't find {name_key} in your contact list. Please say the full email address.")
        to_email = get_input("Say the full email address.").replace(" ", "")

    subject = get_input("What is the subject of your email?")
    content_details = get_input("What should the email say?")

    print("\n--- Collected Input ---")
    print("To: ", to_email)
    print("Subject: ", subject)
    print("Details: ", content_details)
    print("-----------------------\n")

    send_email(to_email, subject, content_details)

def main():
    speak("Welcome! You can say 'read inbox', 'compose mail', or 'exit'.")
    
    while True:
        command = get_input("What would you like to do?").lower()

        if "read" in command and "inbox" in command:
            read_unread_emails()
        elif "compose" in command or "mail" in command:
            compose_email()
        elif "exit" in command or "quit" in command:
            speak("Exiting the program. Goodbye!")
            break
        else:
            speak("Sorry, I didn't understand. Please say 'read inbox', 'compose mail', or 'exit'.")

if __name__ == "__main__":
    main()
