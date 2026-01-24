import json
import os
from typing import Dict

class JsonStorage:
    def __init__(self, filepath: str):
        self.filepath = filepath
        os.makedirs(os.path.dirname(filepath), exist_ok=True)

    def load_accounts(self) -> Dict[int, int]:
        if not os.path.exists(self.filepath):
            return {}

        with open(self.filepath, "r", encoding="utf-8") as f:
            data = json.load(f)


        accounts = {}
        for k, v in data.get("accounts", {}).items():
            accounts[int(k)] = int(v)
        return accounts

    def save_accounts(self, accounts: Dict[int, int]) -> None:
        data = {"accounts": {str(k): v for k, v in accounts.items()}}

        tmp_path = self.filepath + ".tmp"
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)


        os.replace(tmp_path, self.filepath)
