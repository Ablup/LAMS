class Alert:
    def __init__(self, alert_id, is_read, title, message, alert_type):
        self._alert_id = alert_id
        self._is_read = is_read
        self.title = title
        self.message = message
        self.alert_type = alert_type

    # Methods
    def send_alert(self):
        return None

    def mark_as_read(self):
        return None

    def dismiss(self):
        return None

    def to_string(self)->str:
        return "None"

