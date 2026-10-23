from fastapi import Body, FastAPI, HTTPException

app = FastAPI()

sections = {
    "cis2623": {"title": "Web Development", "seats": 20},
    "cis1703": {"title": "Programming I", "seats": 24},
}

# Write your GET and PUT routes below.
