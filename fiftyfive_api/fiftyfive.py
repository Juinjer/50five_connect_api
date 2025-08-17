from fiftyfive_api.const import *
import logging
from urllib3 import encode_multipart_formdata
import requests
import json
from bs4 import BeautifulSoup

_LOGGER = logging.getLogger(__name__)

class FiftyFiveBenelux:

    def __init__(self, country:str):
        if country not in COUNTRY_URL.keys():
            _LOGGER.error("Country code %s is currently not supported", country)
            raise ValueError("Country code %s is currently not supported", country)
        self.host_uri = COUNTRY_URL[country]
        self.api_uri = self.host_uri + "api/ajax"

    @property
    def charging_stations(self):
        return self._charging_stations

    def login(self, username:str, password: str):
        _LOGGER.debug("Logging in with username: %s", username)

        data = {
            "emailField": username,
            "passwordField": password,
            "Login": "Log in"
        }
        body, header = encode_multipart_formdata(data)

        login_uri = self.host_uri + "Login/Login"
        response = requests.post(login_uri, headers={"Content-Type": header}, data=body, allow_redirects=False)
        self.cookies = response.cookies


    def _send_get_request(self, request_data: str) -> str:
        _LOGGER.debug("Sending request: %s", request_data)

        charging_history_uri = self.api_uri
        params = {
            "requests": json.dumps(request_data)
        }

        response = requests.get(charging_history_uri, params=params, cookies=self.cookies)
        return response.text

    def _send_post_request(self, request_data: str) -> str:
        _LOGGER.debug("Sending request: %s", request_data)

        charging_history_uri = self.api_uri
        data = {
            "requests": json.dumps(request_data)
        }

        response = requests.post(charging_history_uri, data=data, cookies=self.cookies)
        return response.text

    def get_charging_history(self) -> list[dict]:
        _LOGGER.info("Fetching charging history")

        history = self._send_get_request(CHARGING_HISTORY)
        history_data = json.loads(history)
        if not history_data:
            _LOGGER.error("No charging history found, something went wrong.")
            return []

        return history_data[1]

    def get_charging_sessions(self) -> list[dict]:
        _LOGGER.info("Fetching charging sessions")

        sessions = self._send_get_request(GET_CHARGING_SESSIONS)
        sessions_data = json.loads(sessions)
        if not sessions_data:
            _LOGGER.error("No charging sessions found, something went wrong.")
            return []

        return sessions_data[0]

    def get_session_details(self, recharge_spot_id: str) -> list[dict]:
        _LOGGER.info("Fetching session details for recharge station ID: %s", recharge_spot_id)

        session = self._send_get_request(GET_SESSION_DETAILS(recharge_spot_id))
        session_data = json.loads(session)
        if not session_data:
            _LOGGER.error("No session details found, something went wrong.")
            return []

        return session_data[0]

    def start_charging_session(self, recharge_spot_id: str, rfid:str) -> None:
        _LOGGER.info("Starting charging session for recharge station ID: %s, with RFID: %s", recharge_spot_id, rfid)

        self._send_get_request(GET_START_CHARGING_SESSION(recharge_spot_id, rfid))

    def stop_charging_session(self, recharge_spot_id: str) -> None:
        _LOGGER.info("Stopping charging session for recharge station ID: %s", recharge_spot_id)

        self._send_get_request(GET_STOP_CHARGING_SESSION(recharge_spot_id))

    def get_charging_cards(self) -> list[str]:
        _LOGGER.info("Fetching charging cards")

        url = self.host_uri + "Cards/List"
        response = requests.get(url, cookies=self.cookies)
        if not response.text:
            _LOGGER.error("No session details found, something went wrong.")
            return []

        return _parse_charging_cards(response.text)

    def is_active_charging_session(self, recharge_spot_id: str) -> bool:
        """
        This needs a few seconds after starting a charging session
        """

        _LOGGER.info("Checking if charging session is active for recharge station ID: %s", recharge_spot_id)

        session = self._send_get_request(GET_SESSION_DETAILS(recharge_spot_id))
        session_data = json.loads(session)
        if not session_data:
            _LOGGER.error("No session details found, something went wrong.")
            return False

        charging_details = session_data[0][0]
        if charging_details["STATUS"] == "0":
            return False
        return True

    def is_logged_in(self) -> bool:
        _LOGGER.info("Checking if user is logged in")

        history = self.get_charging_history()
        if not history:
            return False
        return True

def _parse_charging_cards(html) -> list[str]:
    cards = []
    soup = BeautifulSoup(html, "html.parser")
    cards_html = soup.find_all(lambda tag: tag.has_attr("title") and tag["title"]=="RFID")
    if not cards_html:
        _LOGGER.error("No cards found")
        return []
    for tag in cards_html:
        cards.append(tag.parent.text.strip())
    return cards
