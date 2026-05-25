import requests
from enums.settings import Settings
from utils.logging_and_attach_helper import response_attaching, response_logging


def api_request(method, endpoint, req_body, **kwargs):
    url = f"{Settings.BASE_URL}{endpoint}"
    response = requests.request(method, url, **kwargs)
    response_logging(response)
    response_attaching(response, req_body)
    return response
