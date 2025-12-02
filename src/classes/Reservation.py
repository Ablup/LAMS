#Author: Samuel Dressel
#Related User Stories:E1-UR-02,E2-UR-02,E2-UR-03,E6-UR-02,E6-UR-03
#Purpose:The primary purpose of this class is to track when and what a user booked. This class keeps track for the time, date and place that a user booked. This class also keeps track of assets which are booked.  This class also checks to see if a user has permission to book an asset. 

#importing user class, alert class, asset class, and main.py for menu purposes
import src.main as main
from classes.Log import Log
import sys as sys





class Reservation:
    #all variables were public below

    
    reservation_maker=None#This the name of the user who made the reservation the system can keep track of who made a reservation and whether or not a person successfully made a reservation 
    time_start=None#This is the time that a reservation starts
    time_end=None#This is the time that a reservation starts
    booked_assets=[]#list of booked assets used during reservation
    place=None#This contains the room, location, and space information for the reservation
    alerts=[]#This is a list of pointers to the Alerts that a person who the made reservation has set up to remind themselves about timing and other important stuff about their reservation 

    #Constructors
    def __init__(self,reservation_maker, time_start, time_end,location):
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
    def make_reservation(user,assets,reservations):
    def cancel_reservation(user,reservations):
    def list_user_reservations(user,reservations):
    def list_all_reservations(user,reservations):
    def set_reminders(user,assets,reservations):

    
    
    

    
    
    def print_reservation_menu():
        print("Would you like to:")
        print("1.Book a reservation")
        print("2.Cancel a reservation")
        print("3.See all your current reservations")
        print("4.See all current reservations")
        print("5.Set reminders")
        print("6.Return to main menu")
        print("7.Exit the application")
        
        user_choice=input("Please enter your choice: ")
        return user_choice
    
    def reservation_menu(current_user,assets,reservations):
        print("Welcome to the reservation menu")
        user_choice=0
        while(user_choice!=5):
            user_choice=Reservation.print_reservation_menu()
            if user_choice==1:
                Reservation.make_reservation(current_user,assets,reservations)
                # if reservation is made successfully, log it
                # log = Log()
                # log.record_reservation_log(current_user, new_res) 
                    # this is if make_reservation returns the new reservation 
                    # but no worries if not do what is easier and let me know - Abram
            if user_choice==2:
                Reservation.cancel_reservation(current_user,reservations)
            if user_choice==3:
                Reservation.list_user_reservations(current_user,reservations)
            if user_choice==4:
                if main.User.get_role()=="Lab Asset Manager":
                    Reservation.list_all_reservations(current_user,reservations)
                else:
                    print("You are not the Lab Administrator!")
                    print("Please choose another option")
            if user_choice==5:
                Reservation.set_reminders(current_user,assets,reservations)
            if user_choice==6:
                main.main
            if user_choice==7:
                sys.exit("Exiting Application. Goodbye!")
            else:
                print("Invalid option please try again!")

            



            
        
    

    
    

    



    



