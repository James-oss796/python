from actions import send_email, generate_text, save_note

def route(action_json):
    action = action_json.get("action")
    data = action_json["data"]

    if action == "send_email":
        return send_email(data)
    elif action == "generate_text":
        return generate_text(data)
    elif action == "save_note":
        return save_note(data)
    else:
        raise ValueError(f"Unknown action: {action}")