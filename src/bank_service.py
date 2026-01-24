import random

class BankService:
    def __init__(self, storage):
        self._storage = storage
        self._accounts = self._storage.load_accounts()

    def _save(self) -> None:
        self._storage.save_accounts(self._accounts)

    def create_account(self) -> int:
        for _ in range(10000):
            acc = random.randint(10000, 99999)
            if acc not in self._accounts:
                self._accounts[acc] = 0
                self._save()
                return acc
        raise RuntimeError("Nelze vytvorit novy ucet")

    def account_exists(self, account: int) -> bool:
        return account in self._accounts

    def get_balance(self, account: int) -> int:
        if account not in self._accounts:
            raise ValueError("Ucet neexistuje")
        return self._accounts[account]

    def deposit(self, account: int, amount: int) -> None:
        if amount < 0:
            raise ValueError("Castka musi byt nezaporna")
        if account not in self._accounts:
            raise ValueError("Ucet neexistuje")
        self._accounts[account] += amount
        self._save()

    def withdraw(self, account: int, amount: int) -> None:
        if amount < 0:
            raise ValueError("Castka musi byt nezaporna")
        if account not in self._accounts:
            raise ValueError("Ucet neexistuje")
        if self._accounts[account] < amount:
            raise ValueError("Neni dostatek financnich prostredku")
        self._accounts[account] -= amount
        self._save()

    def remove_account(self, account: int) -> None:
        if account not in self._accounts:
            raise ValueError("Ucet neexistuje")
        if self._accounts[account] != 0:
            raise ValueError("Nelze smazat bankovni ucet na kterem jsou finance")
        del self._accounts[account]
        self._save()

    def total_amount(self) -> int:
        return sum(self._accounts.values())

    def number_of_clients(self) -> int:
        return len(self._accounts)
