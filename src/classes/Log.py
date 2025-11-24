class Log:
    def __init__(self, log_id, timestamp, user_id, description):
        self._log_id = log_id
        self._timestamp = timestamp
        self._user_id = user_id
        self._description = description

    def get_log_id(self):
        return self._log_id

    def get_timestamp(self):
        return self._timestamp

    def get_user_id(self):
        return self._user_id

    def get_description(self) -> str:
        return self._description
