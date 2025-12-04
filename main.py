from fastapi import FastAPI
import requests

URL = "https://swapi.dev/api/"

app = FastAPI()

@app.get("/people/")
def read_people():
    response = requests.get(URL+"people/")
    return response.json()

@app.get("/people/{item_id}")
def read_person(item_id):
    response = requests.get(URL+"people/"+item_id)
    return response.json()


@app.get("/planets/")
def read_planets():
    response = requests.get(URL+"planets/")
    return response.json()

@app.get("/planets/{item_id}")
def read_planet(item_id):
    response = requests.get(URL+"planets/"+item_id)
    return response.json()


@app.get("/starships/")
def read_starships():
    response = requests.get(URL+"starships/")
    return response.json()

@app.get("/starships/{item_id}")
def read_starship(item_id):
    response = requests.get(URL+"starships/"+item_id)
    return response.json()

