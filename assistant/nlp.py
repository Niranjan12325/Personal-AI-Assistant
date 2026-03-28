def process_input(user_input):
    user_input = user_input.lower()

    if "add task" in user_input:
        return "add_task"
    elif "show tasks" in user_input:
        return "show_tasks"
    elif "add note" in user_input:
        return "add_note"
    elif "hello" in user_input or "hi" in user_input:
        return "greeting"
    else:
        return "unknown"