"""
High School Management System API

A super simple FastAPI application that allows students to view and sign up
for extracurricular activities at Mergington High School.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os
from pathlib import Path

app = FastAPI(title="Mergington High School API",
              description="API for viewing and signing up for extracurricular activities")

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=os.path.join(Path(__file__).parent,
          "static")), name="static")

# In-memory activity database
activities = {
    "Chess Club": {
        "description": "Learn strategies and compete in chess tournaments",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 12,
        "participants": ["michael@mergington.edu", "elena@mergington.edu", "theo@mergington.edu", "nadia@mergington.edu", "oscar@mergington.edu", "leah@mergington.edu", "ben@mergington.edu", "zara@mergington.edu"]
    },
    "Programming Class": {
        "description": "Learn programming fundamentals and build software projects",
        "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
        "max_participants": 20,
        "participants": ["emma@mergington.edu", "liam@mergington.edu", "violet@mergington.edu"]
    },
    "Gym Class": {
        "description": "Physical education and sports activities",
        "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
        "max_participants": 30,
        "participants": ["john@mergington.edu", "mia@mergington.edu", "hugo@mergington.edu", "ava@mergington.edu", "caleb@mergington.edu", "nora@mergington.edu", "isaac@mergington.edu", "grace@mergington.edu", "finn@mergington.edu", "maya@mergington.edu", "leo@mergington.edu", "ivy@mergington.edu"]
    },
    "Soccer Team": {
        "description": "Practice soccer skills and compete against other teams",
        "schedule": "Mondays and Thursdays, 4:00 PM - 5:30 PM",
        "max_participants": 22,
        "participants": ["alex.morgan@example.test", "sam.taylor@example.test", "jo.rivera@example.test", "luca.bishop@example.test", "imani.wade@example.test"]
    },
    "Track and Field": {
        "description": "Train for running, jumping, and throwing events",
        "schedule": "Tuesdays and Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 25,
        "participants": ["taylor.chen@example.test", "maya.scott@example.test", "owen.baker@example.test", "cedar.hill@example.test", "jules.cho@example.test", "marley.cole@example.test", "aiden.king@example.test", "lola.king@example.test", "storm.cole@example.test", "wren.price@example.test", "sonny.ford@example.test", "gale.port@example.test", "beau.smith@example.test", "rain.page@example.test"]
    },
    "Drama Club": {
        "description": "Explore acting, stagecraft, and theatrical performance",
        "schedule": "Wednesdays, 3:30 PM - 5:00 PM",
        "max_participants": 18,
        "participants": ["riley.patel@example.test", "remy.bailey@example.test", "cameron.ross@example.test", "winter.lee@example.test", "dylan.nguyen@example.test", "nia.hayes@example.test", "nico.wright@example.test"]
    },
    "Art Studio": {
        "description": "Create artwork using drawing, painting, and mixed media",
        "schedule": "Thursdays, 3:30 PM - 5:00 PM",
        "max_participants": 16,
        "participants": ["jordan.bell@example.test", "london.lee@example.test", "paris.young@example.test", "eden.thomas@example.test", "dakota.king@example.test", "sage.evans@example.test", "phoenix.lane@example.test", "bailey.fox@example.test", "mika.lowe@example.test", "ren.sloan@example.test", "ivy.dunn@example.test"]
    },
    "Science Club": {
        "description": "Conduct experiments and explore scientific concepts",
        "schedule": "Mondays, 3:30 PM - 4:30 PM",
        "max_participants": 20,
        "participants": ["quinn.davis@example.test", "ariel.cox@example.test", "tori.webb@example.test", "corey.ward@example.test"]
    },
    "Debate Team": {
        "description": "Build speaking, research, and argumentation skills",
        "schedule": "Tuesdays, 4:00 PM - 5:30 PM",
        "max_participants": 16,
        "participants": ["drew.bennett@example.test", "lane.hart@example.test", "kendall.sims@example.test", "blair.day@example.test", "kit.elliott@example.test", "shawn.ross@example.test", "devon.palm@example.test", "marley.cole@example.test", "willa.reed@example.test", "cove.watts@example.test", "ash.wells@example.test", "kiran.lee@example.test", "jett.gray@example.test", "toni.kent@example.test", "romeo.fox@example.test"]
    },
    "Cooking Club": {
        "description": "Learn cooking techniques and prepare a variety of dishes",
        "schedule": "Wednesdays, 4:00 PM - 5:30 PM",
        "max_participants": 14,
        "participants": ["blake.ward@example.test", "casey.hill@example.test", "tatum.james@example.test", "jamie.bush@example.test", "reed.ross@example.test", "sky.paul@example.test"]
    },
    "Baking Club": {
        "description": "Practice baking breads, pastries, and desserts",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 14,
        "participants": ["reese.foster@example.test", "cade.mills@example.test", "nova.hale@example.test", "luca.bird@example.test", "kai.rose@example.test", "finley.hayes@example.test", "milan.wood@example.test", "alex.kent@example.test", "luna.park@example.test", "otis.hall@example.test"]
    },
    "Animal Care Club": {
        "description": "Learn about pet care and responsible animal ownership",
        "schedule": "Tuesdays, 3:30 PM - 4:30 PM",
        "max_participants": 15,
        "participants": ["devon.price@example.test", "sage.lane@example.test", "milo.brown@example.test", "ruby.chen@example.test", "zoe.west@example.test", "lola.king@example.test", "nico.dale@example.test", "harper.wells@example.test", "nova.cole@example.test"]
    },
    "Wildlife Conservation Club": {
        "description": "Study local wildlife and participate in conservation projects",
        "schedule": "Thursdays, 3:30 PM - 4:30 PM",
        "max_participants": 20,
        "participants": ["emery.brooks@example.test", "fox.tate@example.test", "leo.chen@example.test", "indigo.wood@example.test", "brook.gill@example.test", "briar.lee@example.test", "fern.doyle@example.test", "birch.neal@example.test", "kai.murphy@example.test", "ren.sloan@example.test", "cove.watts@example.test", "willa.reed@example.test", "rain.page@example.test"]
    }
}


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities():
    return activities


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: str):
    """Sign up a student for an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")

    # Get the specific activity
    activity = activities[activity_name]

    # Validate student is not already signed up
    if email in activity["participants"]:
        raise HTTPException(status_code=400, detail="Student is already signed up")

    # Add student
    activity["participants"].append(email)
    return {"message": f"Signed up {email} for {activity_name}"}


@app.post("/activities/{activity_name}/unregister")
def unregister_from_activity(activity_name: str, email: str):
    """Unregister a student from an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")

    # Get the specific activity
    activity = activities[activity_name]

    # Validate student is signed up
    if email not in activity["participants"]:
        raise HTTPException(status_code=400, detail="Student is not signed up for this activity")

    # Remove student
    activity["participants"].remove(email)
    return {"message": f"Unregistered {email} from {activity_name}"}
