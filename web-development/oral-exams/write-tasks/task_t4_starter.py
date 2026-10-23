from fastapi import Body, FastAPI, HTTPException

app = FastAPI()

menu = {
    "burger": {"name": "GC Burger", "price": 6},
    "salad": {"name": "Garden Salad", "price": 5},
}

# Write your GET and PUT routes below.
