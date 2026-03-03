from decouple import config
from anthropic import Anthropic

_client = Anthropic(api_key=config("ANTHROPIC_API_KEY", default=""))


def get_client() -> Anthropic:
    return _client

