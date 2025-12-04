# Author: Solomon Batenhorst

import json
from pathlib import Path
DATA_FILE = Path(__file__).parent.parent / "data" / "users.json"


class User:
    def __init__(self, username, password, role):
        """ Init the User Role """
        self._username = username
        self._password = password
        self._role = role

    # ----- [Getters] -----
    def get_username(self):
        return self._username

    def get_password(self):
        return self._password

    def get_role(self):
        return self._role

    # ----- [Methods] -----
    @staticmethod
    def login_user(username, password):
        try:
            with open(DATA_FILE, 'r') as f:
                users = json.load(f)

            for user_data in users:
                if user_data['username'] == username and user_data['password'] == password:
                    return User(user_data['username'], user_data['password'], user_data['role'])

            # if no match
            return None

        except FileNotFoundError:
            print(f"JSON File '{DATA_FILE}' Not Found.")
            return None