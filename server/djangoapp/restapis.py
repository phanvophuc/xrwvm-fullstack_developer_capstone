import os
import requests
from urllib.parse import quote
from dotenv import load_dotenv

load_dotenv()

backend_url = os.getenv(
    "backend_url", "http://127.0.0.1:3030"
).rstrip("/")

sentiment_analyzer_url = os.getenv(
    "sentiment_analyzer_url", "http://127.0.0.1:5050"
).rstrip("/")

def get_request(endpoint, **kwargs):
    url = backend_url + "/" + endpoint.lstrip("/")
    response = requests.get(url, params=kwargs, timeout=15)
    response.raise_for_status()
    return response.json()

def analyze_review_sentiments(text):
    url = sentiment_analyzer_url + "/analyze/" + quote(text, safe="")
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    return response.json()

def post_review(data_dict):
    response = requests.post(
        backend_url + "/insert_review",
        json=data_dict,
        timeout=15
    )
    response.raise_for_status()
    return response.json()
