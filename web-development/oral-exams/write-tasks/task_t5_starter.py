from fastapi import Body, FastAPI, HTTPException

app = FastAPI()

events = {
    "chapel": {"place": "Raley Chapel", "time": "10:00"},
    "concert": {"place": "Potter Auditorium", "time": "19:30"},
}

# Write your GET and PUT routes below.
