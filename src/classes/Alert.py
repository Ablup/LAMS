# Author: Brendon Wong
# Editor: Ethan Short
# Purpose: Handles system-wide notifications for Authentication, Inventory, and Status changes.


class Alert:
    def __init__(self):
        pass

    def alert_type(self, status, item=None):
        """Sends the alert type"""
        if status == "low":
            print("ALERT: Inventory Low")
            return self.send_low_alert(item)
        else:
            print(f"ALERT: Status changed to '{status}'")
            return self.send_status_alert(status)

    # --- Login Alerts (FR-09) ---
    @staticmethod
    def alert_failed_login_attempt():
        """Sends a failed login attempt if they input their credentials wrong"""
        return "ALERT: Incorrect username or password"

    @staticmethod
    def notify_asset_manager_of_lockout(user):
        """Notifies asset manager when a user is locked out of their account"""
        # In a real app, this might send an email. For now, it prints to console log.
        print(f"\033[34m[SYSTEM LOG] ALERT: User {user} has been locked out.\033[0m")

    @staticmethod
    def send_account_lockout():
        """Sends an alert that the user is locked out for 5 min"""
        return "ALERT: Your account is temporarily locked due to multiple unsuccessful attempts."

    # --- Low Stock Alert (FR-14) ---
    @staticmethod
    def send_low_alert(item):
        """Sends a low stock alert"""
        # Using ANSI color code (33 is yellow) for visual distinction
        print(f"\033[33mALERT: Item '{item}' is low in stock!\033[0m")

    # --- Asset Status Alert (FR-13) ---
    @staticmethod
    def send_status_alert(status, reason=None, expected_return=None):
        """Sends status update alert for asset"""
        print(f"ALERT: System status changed to: {status}")
        if status == "Out of Service":
            print(f"Reason: {reason}")
            print(f"Expected return: {expected_return}")

    def send_error_alert(self):
        return "ALERT: System is currently 'Out of Service', services will be back up shortly."
