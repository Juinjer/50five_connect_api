# example for starting a charging session
from fiftyfive_api.fiftyfive import FiftyFiveBenelux
import os

if __name__ == "__main__":
    fiftyfive = FiftyFiveBenelux("BE")
    login = os.getenv("login")
    password = os.getenv("password")
    fiftyfive.login(login, password)
    card = fiftyfive.get_charging_cards()
    id = fiftyfive.get_charging_sessions()[0]["IDX"]
    fiftyfive.start_charging_session(id,card)