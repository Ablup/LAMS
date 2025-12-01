# Author: Brendon Wong

class Alert:
    def __init__(self, users):
        pass

    def alert_type(self, status, item=None):
        """Sends the alert type"""
        if status == "low":
            print("ALERT: Inventory Low")
            return self.send_low_alert(item)
        else:
            print(f"ALERT: Status changed to '{status}'")
            return self.send_status_alert(status)
        
# Login Alerts
    @staticmethod
    def alert_failed_login_attempt():
        """Sends a failed login attempt if they input their credentials wrong"""
        return "ALERT: Incorrect username or password"
    
    @staticmethod
    def notify_asset_manager_of_lockout(user):
        """Notifies asset manager when a user is locked out of their account"""
        print(f"ALERT: User {user.username} has been locked out.")

    @staticmethod
    def send_account_lockout():
        """Sends an alert that the user is locked out for 5 min"""
        return "ALERT: Your account is temporarily locked due to multiple unsuccesfful attempts to log in"

# Low Stock Alert
    @staticmethod
    def send_low_alert(item):
        """Sends a low stock alert"""
        low_message = print(f"ALERT: {item}: is low in stock")
        return low_message
    
# Asset Status Alert
    @staticmethod
    def send_status_alert(status, reason=None, expected_return=None):
        """Sends status update alert for asset"""
        print(f"ALERT: System status changed to: {status}")
        if status == "Out of Service":
            print(f"Reason: {reason}")
            print(f"Expected return: {expected_return}")

    def send_error_alert(self):
        return "ALERT: System is currently 'Out of Service', services will be back up shortly."
