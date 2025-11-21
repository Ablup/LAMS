#Author: Samuel Dressel
#Related User Stories:E1-UR-02,E2-UR-02,E2-UR-03,E6-UR-02,E6-UR-03
#Purpose:The primary purpose of this class is to track when and what a user booked. This class keeps track for the time, date and place that a user booked. This class also keeps track of assets which are booked.  This class also checks to see if a user has permission to book an asset. 

class Reservation:
    #all variables were public below
    reservation_maker=None#This the name of the user who made the reservation the system can keep track of who made a reservation and whether or not a person successfully made a reservation 
    time_start=None#This is the time that a reservation starts
    time_end=None#This is the time that a reservation starts
    data=[]#list of pointer to the assets which have been booked and will be used during a reservation
    booked_assets=[]#This contains the room, location, and space information for the reservation
    place=[]#This is a list of pointers to the Alerts that a person who the made reservation has set up to remind themselves about timing and other important stuff about their reservation
    alerts=[]#This is a list of pointers to the Alerts that a person who the made reservation has set up to remind themselves about timing and other important stuff about their reservation 

    #Constructors
    def 



    



