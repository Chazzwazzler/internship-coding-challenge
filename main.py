from fastapi import FastAPI
import requests

import json

URL = "https://swapi.dev/api/"

app = FastAPI()

def clean_data(data):
    if isinstance(data, dict):
        return {k: clean_data(v) for k, v in data.items() if v not in [None, "", [], {}]}
    elif isinstance(data, list):
        return [clean_data(item) for item in data if item not in [None, "", [], {}]]
    else:
        return data

def read_data(section):
    response = requests.get(URL+section).json()
    cleaned_response = clean_data(response)
    return cleaned_response

def sort_by_name(json_data):
    if 'results' in json_data:
        json_data['results'] = sorted(json_data['results'], key=lambda x: x.get('name', ''))
    return json_data

@app.get("/people/")
def read_people():
    response = read_data("people/")
    response = sort_by_name(response)
    return response

@app.get("/people/{item_id}")
def read_person(item_id):
    response = read_data("people/"+item_id)
    return response


@app.get("/planets/")
def read_planets():
    response = read_data("planets/")
    response = sort_by_name(response)
    return response

@app.get("/planets/{item_id}")
def read_planet(item_id):
    response = read_data("planets/"+item_id)
    return response

@app.get("/starships/")
def read_starships():
    response = read_data("starships/")
    response = sort_by_name(response)
    return response

@app.get("/starships/{item_id}")
def read_starship(item_id):
    response = read_data("starships/"+item_id)
    return response

