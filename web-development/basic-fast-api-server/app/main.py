import logging
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from fastapi import FastAPI, HTTPException

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
logger = logging.getLogger(__name__)

app = FastAPI()


@app.get("/")
def read_root():
    logger.info("Handling request for root route")
    return {"message": "Hello, World!"}


@app.get("/time/{tz_name:path}")
def get_time(tz_name: str):
    logger.info("Handling time request for timezone=%s", tz_name)
    try:
        tz = ZoneInfo(tz_name)
    except ZoneInfoNotFoundError:
        logger.warning("Unknown timezone requested: %s", tz_name)
        raise HTTPException(status_code=404, detail=f"Unknown timezone: {tz_name}")

    return {"timezone": tz_name, "time": datetime.now(tz).isoformat()}
