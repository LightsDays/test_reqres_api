import pytest
import os
from dotenv import load_dotenv

@pytest.fixture(scope='session', autouse=True)
def load_env():
    load_dotenv()

@pytest.fixture(scope='session')
def header_auth():
    yield {"x-api-key": os.getenv("REQRES_TOKEN")}