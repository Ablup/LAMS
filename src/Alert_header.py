# Author: Brendon Wong
 # Date: 10/28/25
 # Purpose: The primary responsibilities for this class are to create, manage and deliver alerts to users within the application.

class Alert:
    #the variables below this comment were private in C++
    alert_id=None #Unique identifier for each alert
    is_read=False #Keeps track of read status

    #the variables below this commment were public in C++
    title=None #Short header for alert
    message=None #Full message explaining the alert
    alert_type=None #Type of alert (info, warning, communication, flags, etc)

    #constructor
    def __init__(self, alert_id, title, message, type):
        self.alert_id=alert_id
        self.title=title
        self.message=message
        self.type=type
    
    #Methods
    def send_alert():
    def mark_as_read():
    def dismiss():
    def to_string()->str:
    





