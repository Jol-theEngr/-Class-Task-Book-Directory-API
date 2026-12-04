from fastapi import FastAPI, HTTPException, Response
from typing import Optional

app=FastAPI()
# list of available books below
books = [
    {"title":"Things Fall Apart", "Author": "Chinua Achebe", "year":1956, "availability":True},
    {"title":"Half of a Yellow Sun", "Author": "Chimamanda Ngozi Adichie", "year":2006, "availability":True},
    {"title":"The Alchemist", "Author": "Paulo Coelho", "year":1988, "availability":False},
    {"title":"Purple Hibiscus", "Author": "Chimamanda Ngozi Adichie", "year":2003, "availability":False},
    {"title":"My Little Hen", "Author": "Olamilekan Adeoti", "year":2023, "availability":False},
 
    ]
# 1
@app.get("/")
def greet():
    return("You are welcome.")
@app.get("/health")

# 2
@app.get("/health")
def get_health_status():
    return {"Health status": "Healthy"}

# 3
@app.get("/books")
def get_books():
    available_books= [book for book in books if book["availability"]==True ]
    return available_books

# 4
@app.get("/books/{book_title}")
def get_book_by_title(book_title:str):
    for book in books:
        if book["title"]== book_title:
            return book
    raise HTTPException(status_code=404,detail=f"{book_title} not found") 
