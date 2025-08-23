COUNTRY_URL = {
    "BE": "https://50five-sbelux.evc-net.com/",
    "DE": "https://50five-sde.evc-net.com/",
    "NL": "https://50five-snl.evc-net.com/",
    "LUX": "https://50five-sbelux.evc-net.com/"
}

CHARGER_STATES = {
    "0": "available",
    "400": "reserved",
    "10000": "occupied",
    "20000": "blocked",
    "50000": "occupied_full",
    "4000002f00000000": "faulty",
    "3000000000000000": "no-communication"
}


CHARGING_HISTORY = {
    "0": {
        "handler": "\\LMS\\EV\\AsyncServices\\DashboardAsyncService",
        "method": "occupancy",
        "params": {
            "mode": 7,
            "maxCache": 600
        }
    },
    "1": {
        "handler": "\\LMS\\EV\\AsyncServices\\DashboardAsyncService",
        "method": "current",
        "params": {
            "mode": 7,
            "maxCache": 600
        }
    },
    "2": {
        "handler": "\\LMS\\EV\\AsyncServices\\DashboardAsyncService",
        "method": "transactions",
        "params": {
            "transactions": 10,
            "transactionsMaxAge": None,
            "maxCache": 600
        }
    }
}

GET_CHARGING_SESSIONS = {
    "0": {
        "handler": "\\LMS\\EV\\AsyncServices\\DashboardAsyncService",
        "method": "networkOverview",
        "params": {
            "mode": "id"
        }
    }
}

GET_SESSION_DETAILS = lambda recharge_spot_id: {
    "0": {
        "handler": "\\LMS\\EV\\AsyncServices\\RechargeSpotsAsyncService",
        "method": "overview",
        "params": {
            "rechargeSpotId": f"{recharge_spot_id}"
        }
    }
}

GET_START_CHARGING_SESSION = lambda recharge_spot_id, rfid: {
    "0": {
        "handler": "\\LMS\\EV\\AsyncServices\\RechargeSpotsAsyncService",
        "method": "action",
        "params": {
            "action": "StartTransaction",
            "rechargeSpotId": f"{recharge_spot_id}",
            "clickedButtonId": 0,
            "channel": "1",
            "customer": None,
            "card": f"{rfid}"
        }
    }
}

GET_STOP_CHARGING_SESSION = lambda recharge_spot_id: {
    "0": {
        "handler": "\\LMS\\EV\\AsyncServices\\RechargeSpotsAsyncService",
        "method": "action",
        "params": {
            "action": "StopTransaction",
            "rechargeSpotId": f"{recharge_spot_id}",
            "clickedButtonId": 0,
            "channel": "1"
        }
    }
}

GET_REFRESH_STATUS = lambda recharge_spot_id: {
    "0": {
        "handler": "\\LMS\\EV\\AsyncServices\\RechargeSpotsAsyncService",
        "method": "action",
        "params": {
            "action": "GetStatus",
            "rechargeSpotId": {recharge_spot_id},
            "clickedButtonId": 1
        }
    }
}