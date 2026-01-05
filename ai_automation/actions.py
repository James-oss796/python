import json

def send_email(data):
    return f"Email sent to {data['to']}"

def generate_text(data):
    return f"Generated text: {data['prompt']}"

def save_note(data):
    with open("memory.json", "a") as f:
        f.write(json.dumps(data) + "\n")
    return "Note saved"
