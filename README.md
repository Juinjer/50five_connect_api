# Intro

This is a python implementation to control charging stations with 50Five as a CPO.
Currently only a peblar model charger in Belgium is tested (https://peblar.com/products/ev-charging).

# Functionality

This functionality is working for BE on a peblar model charger:

    - Starting a charging session
    - Stopping a charging session
    - Get an overview of charging sessions
    - Get the charging history
    - Get an overview of cards
    - Get the details for a charging session
    - ...

# TODO's

    - Use this api to integrate the charging station into home assistant
    - ...

# Usage

#### Starting a charging session
`python3 -m tests.start_charging`

or
```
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
```

#### Stopping a charging session
`python3 -m tests.stop_charging`

or
```
username = os.getenv("login")
password = os.getenv("password")

fiftyfive = FiftyFive("BE", username, password)
fiftyfive.login(username, password)

id = fiftyfive.get_charging_sessions()[0]["IDX"]
active = fiftyfive.is_active_charging_session(id)
print("Active charging session: %s", active)
fiftyfive.stop_charging_session(id)
```