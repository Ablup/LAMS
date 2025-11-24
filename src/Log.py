class Log:
    #all variables below were private in C++
    log_id=None
    timestamp=None
    user_id=None
    event_description=None

    #Constructor
    #Initializes a Log instance and populates with the passed parameters 
    def __init__(self,log_id,timestamp,user_id,event_description):
        self.log_id=log_id
        self.timestamp=timestamp
        self.user_id=user_id
        self.event_description=event_description

    #Returns the value of log_id 
    def get_log_id(self)->str:
        return self.log_id
    
    #
    
    #Returns the value of user_id 
    def get_user_id(self)->str:
        return self.user_id 
    
    #Returns the value of the event_description
    def get_event_description(self)->str:
        return self.event_description
    
    #Returns the value of event_description \
    def 




        

        