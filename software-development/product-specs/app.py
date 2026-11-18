import json
import os
import tempfile
import threading
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "meal_ratings.json"
CENTRAL_TIME = ZoneInfo("America/Chicago")
STATIONS = ["Grill", "Pasta", "Pizza", "Salad Bar", "Home Style", "Vegetarian", "Dessert"]
DATA_LOCK = threading.Lock()

app = FastAPI()


@app.exception_handler(RequestValidationError)
async def bad_request_handler(request, exc):
    return JSONResponse(status_code=400, content={"detail": "Bad request"})


def today_string():
    return datetime.now(CENTRAL_TIME).date().isoformat()


def load_data():
    if not DATA_FILE.exists():
        save_data({"meals": [], "ratings": []})
    with DATA_FILE.open("r", encoding="utf-8") as data_file:
        return json.load(data_file)


def save_data(data):
    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        dir=BASE_DIR,
        prefix=".meal_ratings.",
        suffix=".tmp",
        delete=False,
    ) as temporary_file:
        json.dump(data, temporary_file, indent=2)
        temporary_path = Path(temporary_file.name)
    os.replace(temporary_path, DATA_FILE)


def meal_summary(meal, ratings):
    meal_ratings = [rating for rating in ratings if rating["meal_id"] == meal["id"]]
    count = len(meal_ratings)
    average = round(sum(rating["stars"] for rating in meal_ratings) / count, 1) if count else None
    return {**meal, "average": average, "count": count}


def ordered_today_meals(data):
    today = today_string()
    meals = [
        meal_summary(meal, data["ratings"])
        for meal in data["meals"]
        if meal["date"] == today
    ]
    return sorted(
        meals,
        key=lambda meal: (
            meal["average"] is None,
            -meal["average"] if meal["average"] is not None else 0,
            meal["id"],
        ),
    )


def next_id(items):
    return max((item["id"] for item in items), default=0) + 1


def validate_name(body):
    name = body.get("name")
    if not isinstance(name, str) or not name.strip():
        raise HTTPException(status_code=400, detail="Meal name is required.")
    name = name.strip()
    if len(name) > 50:
        raise HTTPException(status_code=400, detail="Meal name must be 50 characters or fewer")
    return name


def validate_station(body):
    station = body.get("station")
    if not isinstance(station, str) or not station.strip():
        raise HTTPException(status_code=400, detail="Station is required")
    if station not in STATIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Station must be one of: {', '.join(STATIONS)}",
        )
    return station


@app.get("/api/meals/today")
async def get_today_meals():
    with DATA_LOCK:
        data = load_data()
    return ordered_today_meals(data)


@app.post("/api/meals", status_code=201)
async def add_meal(body: dict):
    # Keep the read, id assignment, and atomic replacement in one critical section.
    with DATA_LOCK:
        name = validate_name(body)
        station = validate_station(body)
        data = load_data()
        today = today_string()
        duplicate = any(
            meal["date"] == today
            and meal["station"] == station
            and meal["name"].strip().casefold() == name.casefold()
            for meal in data["meals"]
        )
        if duplicate:
            raise HTTPException(
                status_code=400,
                detail="That meal is already on today's menu.",
            )
        meal = {
            "id": next_id(data["meals"]),
            "name": name,
            "station": station,
            "date": today,
        }
        data["meals"].append(meal)
        save_data(data)
    return meal


@app.post("/api/meals/{meal_id}/ratings", status_code=201)
async def add_rating(meal_id: int, body: dict):
    with DATA_LOCK:
        stars = body.get("stars")
        if stars is None or (isinstance(stars, str) and not stars.strip()):
            raise HTTPException(status_code=400, detail="Stars is required")
        if isinstance(stars, bool) or not isinstance(stars, int) or not 1 <= stars <= 5:
            raise HTTPException(
                status_code=400,
                detail="Stars must be a whole number from 1 to 5",
            )
        comment = body.get("comment", "")
        if not isinstance(comment, str):
            raise HTTPException(status_code=400, detail="Comment must be text")
        if len(comment) > 200:
            raise HTTPException(
                status_code=400,
                detail="Comment must be 200 characters or fewer.",
            )

        data = load_data()
        meal = next((item for item in data["meals"] if item["id"] == meal_id), None)
        if meal is None:
            raise HTTPException(status_code=404, detail="Meal not found")
        if meal["date"] != today_string():
            raise HTTPException(
                status_code=400,
                detail="Ratings can only be given to today's meals",
            )

        rating = {
            "id": next_id(data["ratings"]),
            "meal_id": meal_id,
            "stars": stars,
            "comment": comment,
            "created_at": datetime.now(CENTRAL_TIME).strftime("%Y-%m-%d %H:%M"),
        }
        data["ratings"].append(rating)
        save_data(data)
    return rating


@app.get("/api/meals/{meal_id}/ratings")
async def get_meal_ratings(meal_id: int):
    with DATA_LOCK:
        data = load_data()
    meal = next((item for item in data["meals"] if item["id"] == meal_id), None)
    if meal is None:
        raise HTTPException(status_code=404, detail="Meal not found")
    summary = meal_summary(meal, data["ratings"])
    ratings = sorted(
        (rating for rating in data["ratings"] if rating["meal_id"] == meal_id),
        key=lambda rating: rating["id"],
        reverse=True,
    )
    return {"meal": summary, "ratings": ratings}


app.mount("/", StaticFiles(directory=BASE_DIR / "static", html=True), name="static")


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8765)
