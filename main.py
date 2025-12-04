from fastapi import FastAPI, Path, Query
import requests

import json

import math

URL = "https://swapi.dev/api/"
SECTIONS = {
    "people":   {"default_key": "name"},
    "planets":  {"default_key": "name"},
    "starships":{"default_key": "name"},
    "vehicles": {"default_key": "name"},
    "films":    {"default_key": "title"},
}

app = FastAPI()

def clean_data(data):
    if isinstance(data, dict):
        return {k: clean_data(v) for k, v in data.items() if v not in [None, "", [], {}]}
    elif isinstance(data, list):
        return [clean_data(item) for item in data if item not in [None, "", [], {}]]
    else:
        return data

def sort_page(json_data, key: str):
    if 'results' in json_data:
        json_data['results'] = sorted(json_data['results'], key=lambda x: x.get(key, ''))
    return json_data

def fetch(section: str): 
    response = requests.get(URL+section).json() 
    cleaned_response = clean_data(response) 
    return cleaned_response

@app.get("/{section}/")
def read_collection(
    section: str = Path(..., pattern="people|planets|starships|vehicles|films"),
    page: int = Query(1, ge=1),
    key: str = Query(None),
):
    if key is None:
        key = SECTIONS[section]["default_key"]

    endpoint = f"{section}/?page={page}"
    data = fetch(endpoint)
    return sort_page(data, key)

@app.get("/{section}/{item_id}")
def read_item(
    section: str = Path(..., pattern="people|planets|starships|vehicles|films"),
    item_id: int = Path(..., ge=1),
):
    endpoint = f"{section}/{item_id}"
    return fetch(endpoint)

