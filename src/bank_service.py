import random

class BankService:
    def __init__(self):
        self._accounts = {}

    def create_account(self) -> int:
        for _ in range(10000):
            acc = random.randint(10000, 99999)
            if acc not in self._accounts:
                self._accounts[acc] = 0
                return acc
        raise RuntimeError("Nelze vytvorit novy ucet")
