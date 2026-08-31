"""Kitchen service: prepares pizza orders sent to it by the Front Counter server."""
import logging

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

logging.basicConfig(level=logging.INFO, format="%(asctime)s [kitchen] %(levelname)s %(message)s")
logger = logging.getLogger("kitchen")

app = FastAPI(title="Pizza Kitchen Service")

ALLOWED_PIZZAS = {"cheese", "pepperoni", "veggie", "hawaiian"}
ALLOWED_SIZES = {"small", "medium", "large"}

# Extra minutes added to the base prep time depending on pizza size.
PREP_TIME_BY_SIZE = {"small": 8, "medium": 10, "large": 12}


class OrderRequest(BaseModel):
    pizza: str
    size: str


@app.get("/")
def read_root():
    return {"service": "kitchen", "status": "ready to cook"}


@app.post("/prepare")
def prepare_order(order: OrderRequest):
    logger.info("Received order request: pizza=%s size=%s", order.pizza, order.size)

    pizza = order.pizza.lower()
    size = order.size.lower()

    if pizza not in ALLOWED_PIZZAS:
        logger.warning("Rejected order: unknown pizza '%s'", order.pizza)
        raise HTTPException(status_code=400, detail=f"We don't make '{order.pizza}' pizza here.")
    if size not in ALLOWED_SIZES:
        logger.warning("Rejected order: unknown size '%s'", order.size)
        raise HTTPException(status_code=400, detail=f"'{order.size}' isn't a size we offer.")

    prep_time = PREP_TIME_BY_SIZE[size]
    logger.info("Order accepted: %s %s pizza, prepTimeMinutes=%d", size, pizza, prep_time)

    return {
        "pizza": pizza,
        "size": size,
        "status": "in the oven",
        "prepTimeMinutes": prep_time,
        "preparedBy": "kitchen-service",
    }
