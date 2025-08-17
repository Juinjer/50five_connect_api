# example for stopping a charging session
from fiftyfive_api.fiftyfive import FiftyFiveBenelux
import os

login = os.getenv("login")
password = os.getenv("password")

fiftyfive = FiftyFiveBenelux("BE")
fiftyfive.login(login, password)

id = fiftyfive.get_charging_sessions()[0]["IDX"]
active = fiftyfive.is_active_charging_session(id)
print("Active charging session: %s", active)
fiftyfive.stop_charging_session(id)