from datetime import datetime
import json

def get_timestamp():
    date=datetime.now().strftime("%Y%m%d_%H%M%S")
    return date

def save_json(data,filename):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)