from typing import Union
from fastapi import FastAPI
from pydantic import BaseModel
import csv

app = FastAPI()

class Links(BaseModel):
    ID: str
    IMB: str
    TMDB: str


links_list = []

with open("links.csv", newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        link = Links(ID=row['movieId'], IMB=row['imdbId'], TMDB=row['tmdbId'])
        links_list.append(link)    

@app.get("/links")
def get_links():
    return [link.dict() for link in links_list] 

class Rating(BaseModel):
    user: str
    movie: str
    rating: float
    timestamp: str


ratings_list = []
with open("ratings.csv", newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        rating = Rating(user=row['userId'], movie=row['movieId'],
                        rating=float(row['rating']), timestamp=row['timestamp'])
        ratings_list.append(rating)

@app.get("/ratings")
def get_ratings():
    return [rating.dict() for rating in ratings_list]

class Tag(BaseModel):
    user: str
    movie: str
    tag: str
    timestamp: str


tags_list = []
with open("tags.csv", newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        tag = Tag(user=row['userId'], movie=row['movieId'],
                  tag=row['tag'], timestamp=row['timestamp'])
        tags_list.append(tag)

@app.get("/tags")
def get_tags():
    return [tag.dict() for tag in tags_list]
        
