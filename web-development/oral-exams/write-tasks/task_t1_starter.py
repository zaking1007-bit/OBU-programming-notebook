from fastapi import Body, FastAPI, HTTPException

app = FastAPI()

rooms = {
    "agee_101": {"hall": "Agee Residence Center", "beds": 2},
    "kerr_210": {"hall": "Kerr Hall", "beds": 3},
}

# Write your GET and PUT routes below.
