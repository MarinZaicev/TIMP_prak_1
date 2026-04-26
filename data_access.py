from typing import List
from models import URLCheck


class InMemoryRepository:
    def __init__(self):
        self._checks: List[URLCheck] = []

    def save_check(self, check: URLCheck) -> None:
        self._checks.append(check)

    def get_all_checks(self) -> List[URLCheck]:
        return self._checks.copy()