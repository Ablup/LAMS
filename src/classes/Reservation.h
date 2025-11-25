//Author: Samuel Dressel
//Related User Stories:E1-UR-02,E2-UR-02,E2-UR-03,E6-UR-02,E6-UR-03
//Purpose:The primary purpose of this class is to track when and what a user booked. This class keeps track for the time, date and place that a user booked. This class also keeps track of assets which are booked.  This class also checks to see if a user has permission to book an asset. 

#include User.h
#inccude User.cpp

class Reservation{
    public: 
        std::string reservation_maker;//-This the name of the user who made the reservation the system can keep track of who made a reservation and whether or not a person successfully made a reservation 
        std::string time_start;//This is the time that a reservation starts
        std::string time_end;//-This is the time that a reservation ends
        std::string data;//-list of pointer to the assets which have been booked and will be used during a reservation
        std::list <Asset*> booked_assets;//-This contains the room, location, and space information for the reservation
        std::string place;//-This is a list of pointers to the Alerts that a person who the made reservation has set up to remind themselves about timing and other important stuff about their reservation//
        std::list <Alert*> alerts;//-This is a list of pointers to the Alerts that a person who the made reservation has set up to remind themselves about timing and other important stuff about their reservation 
        std::list <Asset*> set_reminder(User* current_owner){};//Takes in a pointer which points to a user who is trying to set up a reservation and sets up the reservation class variables (all except for alerts). If the user has permission to make the reservation, then this function returns that the reservation was successfully made, place information, start and end time of the reservations, assets booked, and the name of the user who made the reservation. If the user does not have permission than the function tells the user their name and that they failed to make a reservation.  
        std::string make_reservation(User* reservation_maker){};//-Checks to see if the current user checking the reservation made the reservation. If the current user set up of the reservation the function allows the user to set Alerts about the reservation. Then function returns the list of Alerts. 
}
