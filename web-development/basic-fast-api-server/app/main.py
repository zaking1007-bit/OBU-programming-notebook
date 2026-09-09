import logging
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from fastapi import FastAPI, HTTPException

LOG_FILE = Path(__file__).resolve().parent.parent / "app.log"
file_handler = logging.FileHandler(LOG_FILE)
file_handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s"))
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
logger.addHandler(file_handler)
logger.propagate = False

app = FastAPI()

student_roster = {
    "student_list" : [
        {
            "name" : "Joe",
            "major" : "ECON"
        },
        {
            "name" : "Fred",
            "major" : "Accounting"
         },
    ]
}

@app.get("/get-student-roster")
def get_student_roster():
    logger.info("Handling request for get-student-roster")
    try: 
        return{ "status" : 200, "the_roster" : student_roster["student_list"] }
    except Exception: 
        logger.warning("Unknown Error")
        raise HTTPException(status_code=404, detail=f"Unknown Error")

@app.get("/get-student-major/{student_name:path}")
def get_student_major(student_name):
    logger.info("Getting major for student: %s", student_name)
    try:
        the_roster = student_roster["student_list"]
        for student in the_roster:
            logger.info("Inspecting student: %s", student["name"])
            if student["name"] == student_name:
                return { "status" :200, "student_name" : student_name, "major" : student["major"] }
        return { "status" : 200, "message" : "Could not find the student"} 
    except Exception:
        logger.warning("Unknown Error")
        raise HTTPException(status_code=404, detail="Unknown Error")

@app.get("/")
def read_root():
    logger.info("Handling request for root route")
    return {"message": "Hello, World!"}

@app.get("/obu/location")
def return_a_message():
    print("Console message")
    return { "location": "Shawnee, OK" }

@app.get("/obu/mascot")
def return_mascot():
    return { "mascot": "Bison"}

@app.get("/time/{tz_name:path}")
def get_time(tz_name: str):
    logger.info("Handling time request for timezone=%s", tz_name)
    try:
        tz = ZoneInfo(tz_name)
    except ZoneInfoNotFoundError:
        logger.warning("Unknown timezone requested: %s", tz_name)
        raise HTTPException(status_code=404, detail=f"Unknown timezone: {tz_name}")

    return {"timezone": tz_name, "time": datetime.now(tz).isoformat()}