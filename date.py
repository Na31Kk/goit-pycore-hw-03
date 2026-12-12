from datetime import datetime

def get_days_from_today(date_str: str):
    try:
        result = datetime.today().date() - datetime.strptime(date_str, "%Y-%m-%d").date()
        return result
    except ValueError:
        return "Invalid date format. Please use YYYY-MM-DD."

print(get_days_from_today("2023-01-01"))