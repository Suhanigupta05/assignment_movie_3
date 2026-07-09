from fastapi import FastAPI,HTTPException
from pydantic import BaseModel 
from typing import Optional

app=FastAPI()

movies = [
 {
 "id": 1,
 "title": "3 Idiots",
 "director": "Rajkumar Hirani",
 "genre": "Comedy Drama",
 "language": "Hindi",
 "release_year": 2009
 },
 {
 "id": 2,
 "title": "Baahubali",
 "director": "S S Rajamouli",
 "genre": "Action Drama",
 "language": "Telugu",
 "release_year": 2015
 }
]


class create_movie(BaseModel):
    title : str
    director : str
    genre : str
    language : str
    release_year : int 



@app.get('/')
def get_movie():
    return movies

@app.get('/movies/{movie_id}')
def get_movie_by_id(movie_id : int):
    for movie in movies:
        if movie["id"]==movie_id:
            return movie
    raise HTTPException(status_code=404,detail="Movie not found")


@app.post('/movies')
def create_the_movie(movie: create_movie):
    new_id=max((movie["id"] for movie  in movies),default=0)+1
    new_movie={
        "id" : new_id,
        "title" : movie.title,
        "director" : movie.director,
        "genre" : movie.genre,
        "language" : movie.language,
        "release_year" : movie.release_year
    }
    movies.append(new_movie)              # new movie data got appened to movies data updates in org 
    return{
        "message" : "New Data Added !!!",
        "new_movie_added" : new_movie     #  we are returning the new movie data only
    }



class update_movie(BaseModel):
    id : int
    title : str
    director : str
    genre : str
    language : str
    release_year : int 


@app.put('/movies/{movie_id}')
def update_movie_by_id(movie_id : int, movie: update_movie):
    for existing_movie in movies:
        if existing_movie["id"]==movie_id:
            existing_movie.update(movie.model_dump())               #  movie data got updated acc to new data to replace at a specific idx updated in org
            return{
                "message" : "successful updation",
                "movie" : existing_movie
            }
    raise HTTPException(status_code=404,detail="Movie Not Found!!!")


class patch_movie(BaseModel):
    id : Optional[int] = None
    title : Optional[str] = None
    director : Optional[str] = None
    genre : Optional[str]= None
    language : Optional[str]= None
    release_year : Optional[int] = None


@app.patch('/movies/{movie_id}')
def patch_by_id(movie_id : int, movie: patch_movie):
    for existing_movie in movies:
        if existing_movie["id"]==movie_id:
            if movie.id is not None:
                existing_movie["id"]=movie.id
            if movie.title is not None:
                existing_movie["title"]=movie.title
            if movie.director is not None:
                existing_movie["director"]=movie.director
            if movie.genre is not None:
                existing_movie["genre"]=movie.genre
            if movie.language is not None:
                existing_movie["language"]=movie.language
            if movie.release_year is not None:
                existing_movie["release_year"]=movie.release_year
            
            return{
                "message" : "Movie Updated Successfully",
                "Updated_movie" : existing_movie
            }
    
    raise HTTPException(status_code=404,detail="Movie Not Found For Updation!!!")

