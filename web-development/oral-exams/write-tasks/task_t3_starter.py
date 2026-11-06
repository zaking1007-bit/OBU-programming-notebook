from fastapi import Body, FastAPI, HTTPException

app = FastAPI()

teams = {
    "bison_blue": {"sport": "basketball", "captain": "Ana"},
    "bison_green": {"sport": "soccer", "captain": "Ben"},
}

# Write your GET and PUT routes below.
#return team with team_id
# /api/teams/{team_id}
@app.get("/api/teams/{team_id}")
def get_team(team_id:str):
    if team_id not in teams:
        raise HTTPException(stauts_code=404)
    return teams[team_id]

#update team_id 
#change captain

@app.post("/api/teams/{team_id}")
def change_captain(team_id:str, request: dict=Body(...)):
    if "captain" not in request:
        raise 

    teams[team_id]["captain"] = request["captain"]

    return teams[team_id]