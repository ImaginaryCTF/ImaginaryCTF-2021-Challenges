import random
import string
import requests

from typing import List, Dict

class AbstractHelper:

    @staticmethod
    class BearerAuth(requests.auth.AuthBase):
        def __init__(self, token: str) -> None:
            self.token = token

        def __call__(self, r) -> requests.models.PreparedRequest:
            r.headers["authorization"] = f"{self.token}"
            return r

    @staticmethod
    def _genS(N) -> str:
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=N))

    @classmethod
    def generate_headers(cls, N, k) -> List[Dict[str, str]]:
        return [{cls._genS(k): cls._genS(k)} for i in range(N)]
