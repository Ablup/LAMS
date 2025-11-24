import json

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
    def login_user(username, password, json_file='data/users.json'):
        try:
            with open(json_file, 'r') as f:
                users = json.load(f)

            for user_data in users:
                if user_data['username'] == username and user_data['password'] == password:
                    return User(user_data['username'], user_data['password'], user_data['role'])

            # if no match
            print("Invalid Username or Password.")
            return None

        except FileNotFoundError:
            print(f"JSON File '{json_file}' Not Found.")
            return None