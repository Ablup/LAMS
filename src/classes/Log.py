# Author: Abram Gallup
# Purpose: Class representing a log entry in the system. Will store data in a JSON file.

import json
import os
from datetime import datetime
class Log:

    LOG_FILE = "data/usage_logs.json"

    def __init__(self):
        self._ensure_log_file_exists()

    def _ensure_log_file_exists(self):
        if not os.path.exists(self.LOG_FILE):
            with open(self.LOG_FILE, 'w') as f:
                json.dump([], f)

    def load_logs(self):
        try:
            with open(self.LOG_FILE, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []

    def save_logs(self, logs):
        with open(self.LOG_FILE, 'w') as f:
            json.dump(logs, f, indent=4)

    def record_reservation_log(self, user, reservation):
        logs = self.load_logs()
        new_log_id = len(logs) + 1

        log_entry = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "user_id": user.get_username(),
            "start_time": reservation.time_start,
            "end_time": reservation.time_end,
            "asset_id": [asset.get_asset_name() for asset in reservation.booked_assets],
            "status": [asset.get_status() for asset in reservation.booked_assets],
            "log_id": new_log_id
        }

        logs.append(log_entry)
        self.save_logs(logs)

        print("\n[LOG RECORDED] Usage log saved successfully.")

    def print_logs(self):
        logs = self.load_logs()
        print("\n----- USAGE LOGS -----")
        if not logs:
            print("No usage logs found.")
            return

        for entry in logs:
            print(f"\nUser: {entry['user_id']}")
            print(f"Timestamp: {entry['timestamp']}")
            print(f"Start: {entry['start_time']}")
            print(f"End: {entry['end_time']}")
            print(f"Assets: {entry['asset_id']}")
            print(f"Status: {entry['status']}")
            print(f"Log ID: {entry['log_id']}")
            print("-" * 40)

    """ Getters, currently not being used

    def get_log_id(self):
        return self._log_id

    def get_timestamp(self):
        return self._timestamp

    def get_user_id(self):
        return self._user_id

    def get_description(self) -> str:
        return self._description
    """
def record_cancellation_log(self, user, reservation):
        logs = self.load_logs()
        new_log_id = len(logs) + 1

        log_entry = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "user_id": user.get_username(),
            "canceled_reservation_owner": reservation.get_reservation_maker(),
            "start_time": reservation.get_time_start(),
            "end_time": reservation.get_time_end(),
            "asset_id": [asset.get_asset_name() for asset in reservation.booked_assets],
            "status": [asset.get_status() for asset in reservation.booked_assets],
            "log_type": "Cancellation",
            "log_id": new_log_id
        }

        logs.append(log_entry)
        self.save_logs(logs)
        print("\n[LOG RECORDED] Cancellation log saved successfully.")
