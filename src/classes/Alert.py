# Author: Brendon Wong

from User import User

class Alert:
    def __init__(self, users):
        self.users = users

    def alert_type(self, status, item=None):
        """Sends the alert type"""
        if status == "low":
            print("ALERT: Inventory Low")
            return self.send_low_alert(item)
        else:
            print(f"ALERT: Status changed to '{status}'")
            return self.send_status_alert(status)
        
# Login Alerts
    def alert_failed_login_attempt(self):
        """Sends a failed login attempt if they input their credentials wrong"""
        return "ALERT: Incorrect username or password"
    
    def notify_asset_manager_of_lockout(self, user):
        """Notifies asset manager when a user is locked out of their account"""
        managers = [u for u in self.users if u.role == "Lab Asset Manager"]
        for m in managers:
            print(f"ALERT: User {user.username} has been locked out.")

    def send_account_lockout(self):
        """Sends an alert that the user is locked out for 5 min"""
        return "ALERT: Your account is temporarily locked due to multiple unsuccesfful attempts to log in"


# Low Stock Alert
    def send_low_alert(self, item):
        """Sends a low stock alert"""
        low_message = print(f"{item}: is low in stock")
        return low_message
    
# Asset Status Alert
    def send_status_alert(self, status):
        """Sends status update alert for asset"""
        def _expected_return():
            message = input("Enter reason: ")
            date = input("Expected return date: ")
            return f"{message}\n{date}\n"

        title = print(f"ALERT: System is currently: '{status}'")
        if status == "Out of Service":
            print(_expected_return())
        return title

    def send_error_alert(self):
        return "ALERT: System is currently 'Out of Service', services will be back up shortly."



