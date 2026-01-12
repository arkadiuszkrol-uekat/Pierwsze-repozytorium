from typing import Union
from fastapi import FastAPI
from pydantic import BaseModel
import csv

app = FastAPI()

class Movie(BaseModel):
    ID: str
    title: str
    genres: str


movies_list = []

with open("movies.csv", newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        movie = Movie(ID=row['movieId'], title=row['title'], genres=row['genres'])
        movies_list.append(movie)    

@app.get("/movies")
def get_movies():
    return [movie.dict() for movie in movies_list] 