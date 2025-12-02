class Alert:
    def __init__(self):
        pass
    
    def alert_type(self, status, item=None):
        """Sends the alert type"""
        if status == "low":
            print("Inventory Low")
            return self.send_low_alert(item)
        else:
            print(f"Status changed to '{status}'")
            return self.send_status_alert(status)
        


    def send_low_alert(self, item):
        """Sends a low stock alert"""
        low_message = print(f"ALERT: {item}: is low in stock")
        return low_message
    

    def send_status_alert(self, status):
        """Sends status update alert"""
        def _expected_return():
            message = input("Enter reason: ")
            date = input("Expected return date: ")
            time = input("Expected return time: ")
            return f"{message}\n{date}\n{time}"

        title = print(f"System is currently: '{status}'")
        if status == "Out of Service":
            print(_expected_return())

        return title

    def send_error_alert(self):
        return "System is currently 'Out of Service', services will be back up shortly."
