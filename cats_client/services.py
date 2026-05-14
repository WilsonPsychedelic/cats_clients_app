import requests

API_BASE = "http://127.0.0.1:8000/api/cats/"
TOKEN = "4fde36269d322c21888b69fb30e2bab6b2197a9b"

HEADERS = {
    "Authorization": f"Token {TOKEN}"
}


def get_all_cats():
    response = requests.get(API_BASE, headers=HEADERS)
    response.raise_for_status()
    return response.json()

def get_cat(cat_id):
    response = requests.get(f"{API_BASE}{cat_id}/", headers=HEADERS)
    response.raise_for_status()
    return response.json()

def create_cat(data):
    response = requests.post(API_BASE, json=data, headers=HEADERS)
    response.raise_for_status()
    return response.json()

def update_cat(cat_id, data):
    response = requests.put(f"{API_BASE}{cat_id}/", json=data, headers=HEADERS)
    response.raise_for_status()
    return response.json()

def delete_cat(cat_id):
    response = requests.delete(f"{API_BASE}{cat_id}/", headers=HEADERS)
    response.raise_for_status()