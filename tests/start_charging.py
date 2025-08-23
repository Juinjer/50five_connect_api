# example for starting a charging session
from fiftyfive_api.fiftyfive import FiftyFive
import os
import time

if __name__ == "__main__":
    username = os.getenv("login")
    password = os.getenv("password")
    fiftyfive = FiftyFive("BE", username, password)
    fiftyfive.check_token()
    card = fiftyfive.get_charging_cards()[0]
    id = fiftyfive.get_charging_sessions()[0]["IDX"]
    print(card, id)
    print(fiftyfive.get_charger_details(id))
    fiftyfive.start_charging_session(id,card)
    time.sleep(30)

    print(fiftyfive.get_charger_details(id))