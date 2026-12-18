from datetime import datetime

def validate_task_title(title):
    if len(title) == 0:
        print("Error: Title cannot be empty.")
        return False
    if len(title) > 100:
        print("Error: Title must be at most 100 characters.")
        return False
    return True

def validate_task_description(description):
    if len(description) == 0:
        print("Error: Description cannot be empty.")
        return False
    if len(description) > 500:
        print("Error: Description must be at most 500 charcters.")
        return False
    return True

def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        print("Error: Due date must be in YYYY-MM-DD format.")
        return False
