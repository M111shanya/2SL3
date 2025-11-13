import pandas as pd
from datetime import datetime
import os
from functools import wraps

LOG_FILE = 'logs.csv'
COLUMNS = ['id', 'pc_username', 'function_name', 'Date', 'Time']

def log_to_csv(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            df = pd.read_csv(LOG_FILE)
        except FileNotFoundError:
            df = pd.DataFrame(columns=COLUMNS)
        
        new_id = (df['id'].max() + 1) if not df.empty else 1
        
        username = os.getlogin()
        
        function_name = func.__name__
        
        now = datetime.now()
        date_str = now.strftime('%d.%m.%Y')
        time_str = now.strftime('%H:%M:%S')
        
        new_log_entry = pd.DataFrame([{
            'id': new_id,
            'pc_username': username,
            'function_name': function_name,
            'Date': date_str,
            'Time': time_str
        }])
        
        df = pd.concat([df, new_log_entry], ignore_index=True)

        df.to_csv(LOG_FILE, index=False)
        
        return func(*args, **kwargs)

    return wrapper
