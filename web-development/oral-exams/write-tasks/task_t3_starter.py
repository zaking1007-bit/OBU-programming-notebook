from fastapi import Body, FastAPI, HTTPException

app = FastAPI()

teams = {
    "bison_blue": {"sport": "basketball", "captain": "Ana"},
    "bison_green": {"sport": "soccer", "captain": "Ben"},
}

# Write your GET and PUT routes below.
