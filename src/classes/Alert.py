# Author: Brendon Wong

import json
from pathlib import Path
from datetime import datetime

# Path to alerts.json
ALERTS_FILE = Path(__file__).parent.parent / "data" / "alerts.json"

class Alert:
    def __init__(self):
        # Ensure the alerts file exists
        if not ALERTS_FILE.exists():
            with open(ALERTS_FILE, "w") as f:
                json.dump([], f)

    def _log_alert(self, message, alert_type="General", item=None):
        """Internal method to log alerts to alerts.json"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        alert_record = {
            "timestamp": timestamp,
            "type": alert_type,
            "message": message,
            "item": item
        }
        try:
            # Load existing alerts
            with open(ALERTS_FILE, "r") as f:
                alerts = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            alerts = []

        # Append new alert and save
        alerts.append(alert_record)
        with open(ALERTS_FILE, "w") as f:
            json.dump(alerts, f, indent=4)

    def alert_type(self, status, item=None):
        """Sends the alert type"""
        if status == "low":
            print("ALERT: Inventory Low")
            msg = self.send_low_alert(item)
            self._log_alert(msg, alert_type="Inventory", item=item)
            return msg
        else:
            print(f"ALERT: Status changed to '{status}'")
            msg = self.send_status_alert(status)
            self._log_alert(msg, alert_type="Status")
            return msg
        
    # Login Alerts
    @staticmethod
    def alert_failed_login_attempt():
        """Sends a failed login attempt if they input their credentials wrong"""
        msg = "ALERT: Incorrect username or password"
        Alert()._log_alert(msg, alert_type="Login")
        return msg
    
    @staticmethod
    def notify_asset_manager_of_lockout(user):
        """Notifies asset manager when a user is locked out of their account"""
        msg = f"ALERT: User {user.username} has been locked out."
        print(msg)
        Alert()._log_alert(msg, alert_type="Login", item=user.username)

    @staticmethod
    def send_account_lockout():
        """Sends an alert that the user is locked out for 5 min"""
        msg = "ALERT: Your account is temporarily locked due to multiple unsuccessful attempts to log in"
        Alert()._log_alert(msg, alert_type="Login")
        return msg

    # Low Stock Alert
    @staticmethod
    def send_low_alert(item):
        """Sends a low stock alert"""
        msg = f"{item}: is low in stock"
        print(msg)
        Alert()._log_alert(msg, alert_type="Inventory", item=item)
        return msg
    
    # Asset Status Alert
    @staticmethod
    def send_status_alert(status, reason=None, expected_return=None):
        """Sends status update alert for asset"""
        msg = f"ALERT: System status changed to: {status}"
        print(msg)
        if status == "Out of Service":
            if reason:
                print(f"Reason: {reason}")
                msg += f" | Reason: {reason}"
            if expected_return:
                print(f"Expected return: {expected_return}")
                msg += f" | Expected return: {expected_return}"
        Alert()._log_alert(msg, alert_type="Status")
        return msg

    def send_error_alert(self):
        msg = "ALERT: System is currently 'Out of Service', services will be back up shortly."
        self._log_alert(msg, alert_type="Error")
        return msg
    
    def print_alerts():
        try:
            with open(ALERTS_FILE, "r") as f:
                alerts = json.load(f)
        except FileNotFoundError:
            print("No alerts found.")
            return
        except json.JSONDecodeError:
            print("Error reading alerts file.")
            return

        if not alerts:
            print("No alerts to display.")
            return

        print("--- Alerts Log ---")
        for alert in alerts:
            timestamp = alert.get("timestamp", "N/A")
            alert_type = alert.get("type", "General")
            item = alert.get("item", "")
            message = alert.get("message", "")
            print(f"[{timestamp}] ({alert_type}) {message} {f'| Item: {item}' if item else ''}")
        print("--- End of Alerts ---")