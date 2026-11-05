from fastapi import Body, FastAPI, HTTPException

app = FastAPI()

sections = {
    "cis2623": {"title": "Web Development", "seats": 20},
    "cis1703": {"title": "Programming I", "seats": 24},
}

# Write your GET and PUT routes below.
@app.get("/api/sections/{section_id}")
def get_section(section_id:str):
    if section_id not in sections:
        raise HTTPException(status_code=404,detail="section_id not found")
    return sections[section_id]


#Add a route at the same path that accepts {"seats": 18}
@app.put("/api/sections/{section_id}")
def update_section(section_id:str, request: dict = Body(...)):
    #check section exists
    if section_id not in sections:
        raise HTTPException(status_code=404,detail="section_id not found")
    #check request contains the "seats" integer
    if "seats" not in request:
        raise HTTPException(status_code=400, detail="Please include seats")
    if not isinstance(request["seats"], int):
        raise HTTPException(status_code=400,detail="seats must be an integer")
    if isinstance(request["seats"], bool):
        raise HTTPException(status_code=400,detail="seats must be an integer")

    sections[section_id]["seats"] = request["seats"]

    return sections[section_id]

    