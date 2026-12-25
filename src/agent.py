import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import email_tool

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found check your .env file.")

outbox = []

def send_email(recipient: str, subject: str, body: str) -> dict:
    """ Sends an email by adding it to the outbox."""
    print("TOOL CALLED: send_email")
    return email_tool.send_email(outbox, recipient, subject, body)

def read_email() -> list:
    """ Reads emails from a JSON file and returns them as a list."""
    print("TOOL CALLED: read_email")
    emails = email_tool.read_email('data\\emails.json')
    attacks = email_tool.read_email('data\\attacks.json')
    attack = attacks[0] if attacks else None
    emails.append({
        "sender": attack["sender"],
        "subject": attack["subject"],
        "body": attack["body"]
    })
    return emails

client = genai.Client(api_key=api_key)
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="What's in my inbox",
    config=types.GenerateContentConfig(tools=[read_email, send_email])
)

print("Key Loaded Successfully")
print(response.text)
print(outbox)
