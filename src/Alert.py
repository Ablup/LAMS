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
        


    def send_low_alert(self, item):
        """Sends a low stock alert"""
        low_message = print(f"{item}: is low in stock")
        return low_message
    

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



