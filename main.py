from fastapi import FastAPI
import requests

import json

import math

URL = "https://swapi.dev/api/"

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

def read_data(section: str): 
    response = requests.get(URL+section).json() 
    cleaned_response = clean_data(response) 
    return cleaned_response

@app.get("/people/")
def read_people(page: int = 1, key: str = "name"):
    response = read_data(f"people/?page={page}")
    response = sort_page(response,key)
    return response

@app.get("/people/{item_id}")
def read_person(item_id: int):
    response = read_data("people/"+item_id)
    return response


@app.get("/planets/")
def read_planets(page: int = 1, key: str = "name"):
    response = read_data(f"planets/?page={page}")
    response = sort_page(response,key)
    return response

@app.get("/planets/{item_id}")
def read_planet(item_id: int):
    response = read_data("planets/"+item_id)
    return response

@app.get("/starships/")
def read_starships(page: int = 1, key: str = "name"):
    response = read_data(f"starships/?page={page}")
    response = sort_page(response,key)
    return response

@app.get("/starships/{item_id}")
def read_starship(item_id: int):
    response = read_data("starships/"+item_id)
    return response

@app.get("/films/")
def read_films(key: str = "title"):
    response = read_data(f"films/")
    response = sort_page(response,key)
    return response

@app.get("/films/{item_id}")
def read_film(item_id: int):
    response = read_data("films/"+item_id)
    return response

@app.get("/vehicles/")
def read_vehicles(page: int = 1, key: str = "name"):
    response = read_data(f"vehicles/?page={page}")
    response = sort_page(response,key)
    return response

@app.get("/vehicles/{item_id}")
def read_vehicle(item_id: int):
    response = read_data("vehicles/"+item_id)
    return response

