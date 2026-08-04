import json
import requests
from utils.helper import save_json
from config.config import API_URL,RAW_FOLDER
from utils.helper import get_timestamp
import os

def build_url(limit):
    url=f"{API_URL}?limit={limit}"
    return url

def fetch_data(url):
    response=requests.get(url)
    response.raise_for_status()
    data=response.json()
    return data

def save_raw_data(data):
    timestamp=get_timestamp()
    filename = os.path.join(RAW_FOLDER, f"raw_{timestamp}.json")
    save_json(data, filename)

def extract_data(limit):
    url=build_url(limit)
    data=fetch_data(url)
    save_raw_data(data)
    return data
    