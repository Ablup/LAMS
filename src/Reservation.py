#Author: Samuel Dressel
#Related User Stories:E1-UR-02,E2-UR-02,E2-UR-03,E6-UR-02,E6-UR-03
#Purpose:The primary purpose of this class is to track when and what a user booked. This class keeps track for the time, date and place that a user booked. This class also keeps track of assets which are booked.  This class also checks to see if a user has permission to book an asset. 

class Reservation:
    #all variables were public below

    
    reservation_maker=None#This the name of the user who made the reservation the system can keep track of who made a reservation and whether or not a person successfully made a reservation 
    time_start=None#This is the time that a reservation starts
    time_end=None#This is the time that a reservation starts
    booked_assets=[]#list of booked assets used during reservation
    place=None#This contains the room, location, and space information for the reservation
    alerts=[]#This is a list of pointers to the Alerts that a person who the made reservation has set up to remind themselves about timing and other important stuff about their reservation 

    #Constructors
    def __init__(self,reservation_maker, time_start, time_end,location)
        self.reservation_maker=reservation_maker
        self.time_start=time_start
        self.time_end=time_end
        self.place=location
    
    #Getters

    def get_reservation_maker(self):
        return self.reservation_maker
    
    def get_time_end(self):
        return self.reservation_maker
    
    def get_time_start(self):
        return self.time_start
    
    def get_location(self):
        return self.place
    
    def get_alerts(self):
        return self.alerts
    
    def get_booked_assets(self):
        return self.booked_assets
    
    #setters
    def set_reservation_maker(self,user):
        self.reservation_maker=user
        return
    
    def set_time_start(self,time_start):
        self.time_start=time_start
        return
    
    def set_time_end(self,time_end):
        self.time_end=time_end
        return
    
    def set_place(self,location):
        self.place=location
        return
    
    def set_alerts(self,alerts):
        self.alerts=alerts
        return
    
    def set_booked_assets(self,assets):
        self.booked_assets=assets
        return
    
    #Methods
    def make_reservation(reservation_maker):

    def set_reminder(current_owner):
    

    
    

    



    



