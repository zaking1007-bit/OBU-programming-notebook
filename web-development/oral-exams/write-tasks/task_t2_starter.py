from fastapi import Body, FastAPI, HTTPException

app = FastAPI()

books = {
    "b100": {"title": "The Pilgrim's Progress", "copies": 3},
    "b200": {"title": "Mere Christianity", "copies": 0},
}

# Write your GET and PUT routes below.
