from datetime import datetime

def format_date(date_string):
   return datetime.strptime(date_string, "%B %d, %Y").date().isoformat()


format_date("December 6, 2025")