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

    def __init__(self,reservation_maker, time_start, time_end)
        self.reservation_maker=reservation_maker
        self.time_start=time_start
        self.time_end=time_end
    
    #Getters

    def get_reservation_maker(self):
        return self.reservation_maker
    
    def get_time_end(self):
        return self.reservation_maker
    
    def get_time_start(self):
        return self.time_start
    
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
    
    def set_booked_assets(self,assets):
        self.booked_assets=assets
        return
    
    #Methods

    def print_reservation(self):
        print("Reservation Owner: " + self.reservation_maker())
        print("Reservation Start: "+self.get_time_start())
        print("Reservation End: "+self.get_time_end())
        print("Below is a List of Booked Assets:")
        main.Asset.list_assets(self.booked_assets)

    def make_reservation(user,assets,reservations,logs):
        current_datetime=main.datetime.datetime.now()
        temp_assets=assets
        asset_booking_done=False
        main.Asset.list_assets_for_reservation(assets)
        booked_assets=[]
        user_asset_choice=None
        selected_quantity=0
        list_of_quantities=[]
        
        if user.get_role()!="Research Student":
            while asset_booking_done==False:
                if len(temp_assets)== 0:
                    print("No more assets left to book")
                    break
                prompting=False
                main.Asset.remove_unreservable_assets(temp_assets)
                user_asset_choice=input("Enter Name of Asset to be Booked: ")
                if main.Asset.does_asset_exist(assets,user_asset_choice)==False:
                    asset_booking_done==True
                    print("Reservation Failed! Asset Name Doesn't Exist or You Have Already Booked the Asset On This Reservation")
                    log=main.Log(user.get_username()+"Failed_Reservation",current_datetime,user.username_role(),"User failed to make a reservation")
                    logs.append(log)
                    return
                if main.Asset.get_booked_assets(assets,user_asset_choice).get_type=="Consumable":
                    quantity_max=main.Asset.get_booked_assets(assets,user_asset_choice).get_quantity()
                    while 1>selected_quantity or selected_quantity>quantity_max:
                        print("You are currently booking for a consumable item")
                        selected_quantity=input("Please enter an item quantity between 1 and quantity of the consumable: ")
                        try:
                            int_val=int(selected_quantity)
                        except ValueError:
                            print("Invalid Input!")
                        if selected_quantity<1 or selected_quantity<quantity_max:
                            print("Invalid Input!")
                    list_of_quantities.append(selected_quantity)
                    selected_quantity=0
                booked_assets.append(main.Asset.get_booked_assets(assets,user_asset_choice))
                while prompting==False:
                    user_input=input("Please 1 to continue booking assets or 2 to enter start and end time: ")
                    if int(user_input)==1:
                        prompting==True
                    if int(user_input)==2:
                        asset_booking_done=True
                    else:
                        ("Incorrect Prompt Entry!")
            main.Asset.remove_already_booked(temp_assets,user_asset_choice)
            user_datetime_start=input("Enter start date and time (YYYY-MM-DD HH:MM:SS): ")
            format_str = "%Y-%m-%d %H:%M:%S"
            start_datetime = main.datetime.datetime.strptime(user_datetime_start, format_str)
            if start_datetime<current_datetime:
                log=main.Log(user.get_role()+"Failed_Reservation",current_datetime,user.get_role(),"User failed to make a reservation")
                logs.append(log)
                return 
            user_datetime_end=input("Enter end date and time (YYYY-MM-DD HH:MM:SS): ")
            end_datetime = main.datetime.datetime.strptime(user_datetime_end, format_str)
            if end_datetime<current_datetime or end_datetime<start_datetime:
                log=main.Log(user.get_username()+"Failed_Reservation",current_datetime,user.get_username(),"User failed to make a reservation")
                logs.append(log)
                return 
            booked_assets_check=main.Asset.asset_date_reservation_checker(booked_assets,start_datetime)
            if booked_assets_check==False:
                log=main.Log(user.get_username()+"Failed_Reservation",current_datetime,user.get_username(),"User failed to make a reservation")
                logs.append(log)
                return 
            booking_reservation=Reservation(user.get_username(),start_datetime,end_datetime)
            booking_reservation.set_booked_assets(booked_assets)
            main.Asset.change_status_and_end_datetimes(booked_assets,end_datetime,list_of_quantities)   
            reservations.append(booking_reservation)
            print("Reservation Successful!")
            print("Reservation Information is Below:")
            booking_reservation.print_reservation()

        elif user.get_role()=="Research Student":
            prompting=False
            main.Asset.remove_unreservable_assets(temp_assets)
            user_asset_choice=input("Enter Name of Asset to be Booked: ")
            if main.Asset.does_asset_exist(assets,user_asset_choice)==False:
                asset_booking_done==True
                print("Reservation Failed! Asset Name Doesn't Exist or You Have Already Booked the Asset On This Reservation")
                log=main.Log(user.get_username()+"Failed_Reservation",current_datetime,user.username_role(),"User failed to make a reservation")
                logs.append(log)
                return
            if main.Asset.get_booked_assets(assets,user_asset_choice).get_type=="Consumable":
                quantity_max=main.Asset.get_booked_assets(assets,user_asset_choice).get_quantity()
                while 1>selected_quantity or selected_quantity>quantity_max:
                    print("You are currently booking for a consumable item")
                    selected_quantity=input("Please enter an item quantity between 1 and quantity of the consumable: ")
                    try:
                        int_val=int(selected_quantity)
                    except ValueError:
                        print("Invalid Input!")
                    if selected_quantity<1 or selected_quantity<quantity_max:
                        print("Invalid Input!")
                    list_of_quantities.append(selected_quantity)
                    selected_quantity=0
            booked_assets.append(main.Asset.get_booked_assets(assets,user_asset_choice))
            user_datetime_start=input("Enter start date and time (YYYY-MM-DD HH:MM:SS): ")
            format_str = "%Y-%m-%d %H:%M:%S"
            start_datetime = main.datetime.datetime.strptime(user_datetime_start, format_str)
            if start_datetime<current_datetime:
                log=main.Log(user.get_role()+"Failed_Reservation",current_datetime,user.get_role(),"User failed to make a reservation")
                logs.append(log)
                return 
            user_datetime_end=input("Enter end date and time (YYYY-MM-DD HH:MM:SS): ")
            end_datetime = main.datetime.datetime.strptime(user_datetime_end, format_str)
            if end_datetime<current_datetime or end_datetime<start_datetime:
                log=main.Log(user.get_username()+"Failed_Reservation",current_datetime,user.get_username(),"User failed to make a reservation")
                logs.append(log)
                return 
            booked_assets_check=main.Asset.asset_date_reservation_checker(booked_assets,start_datetime)
            if booked_assets_check==False:
                log=main.Log(user.get_username()+"Failed_Reservation",current_datetime,user.get_username(),"User failed to make a reservation")
                logs.append(log)
                return 
            booking_reservation=Reservation(user.get_username(),start_datetime,end_datetime)
            booking_reservation.set_booked_assets(booked_assets)
            main.Asset.change_status_and_end_datetimes(booked_assets,end_datetime,list_of_quantities)   
            reservations.append(booking_reservation)
            print("Reservation Successful!")
            print("Reservation Information is Below:")
            booking_reservation.print_reservation()


            



        
        
        

        
    

    def cancel_reservation(user,reservations):
        user_reservations_list=[]
        still_canceling=True
        if user.get_role()=="Lab Asset Manager":
            while still_canceling==True:
                user_input=input("Enter a username to see any User's Reservations: ")
                if check_for_users_reservations(reservations,user_input):
                    user_reservations_list=create_user_reservations_list(user_input,reservations)
                    user_input=-1
                    while user_input<0 or user_input>len(user_reservations_list)-1:
                        user_input2=input("Please enter the number from the list of reservations")
                        if 0<int(user_input)<len(user_reservations_list)-1:
            
                            delete_reservation(index,reservations)
                            #log deletion
                            still_canceling=False
                        else:
                            ("Invalid Option!")    
                else:
                    print("No Reservations Under the Username you Chose Please Try Again!")
            return
        else:
            if user.get_role()!=Research_Student:
                        user_reservations_list=create_user_reservations_list(user,reservations)
                        user_input=-1
                        while user_input<0 or user_input>len(user_reservations_list)-1:
                            user_input2=input("Please enter the number from the list of reservations")
                            if 0<int(user_input2)<len(user_reservations_list)-1 and :
                                print("Reservation Successfully Canceled! Reservation Description is Below:")
                                reservations[user_input2].print_reservation()
                                delete_reservation(user_input,reservations)
                                #log deletion
                                

                            else:
                                ("Invalid Option!")    
            if user.get_role()=="Research Student":
                user_reservations_list=create_user_reservations_list(user,reservations)
                user_input=-1
                while user_input<0 or user_input>len(user_reservations_list)-1:
                    user_input2=input("Please enter the number from the list of reservations")
                    if 0<int(user_input2)<len(user_reservations_list)-1 and reservations[user_input2].get_start_time()>main.datetime.datetime.now():
                        print("Reservation Successfully Canceled! Reservation Description is Below:")
                        reservations[user_input2].print_reservation()
                        delete_reservation(user_input,reservations)
                        #log deletion
                                
                    else:
                        ("Invalid Option!") 
             

            else:
                print("No Reservations Under the Your Name Sorry!")
                return

    def check_for_users_reservations(reservations,user_input):
        for r in reservations:
            if r.get_reservation_maker()==user_input:
                return True
        return False   

    def check_for_users_reservations(reservations,user_input):
        for r in reservations:
            if r.get_reservation_maker()==user_input:
                return True
        return False

    def create_user_reservations_list(username,reservations):
        user_reservations_list=[]
        for r in reservations:
            if r.get_reservation_owner()==username():
                user_reservations_list.append(r)
        return user_reservations_list


    def list_user_reservations(username,reservations):
        for r in reservations:
            if r.get_reservation_owner()==username():
                print("Reservation "+ reservation_number + ":")
                r.print_reservation()
                print("------------------------------------------")
                reservation_number+=1
  
    def list_all_reservations(user,reservations):
        print("Here is a list of all Reservations")
        reservation_number=1
        for r in reservations:
            print("Reservation "+ reservation_number + ":")
            r.print_reservation()
            print("------------------------------------------")
            reservation_number+=1
    
    
    

    
    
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
        print("Welcome to the Reservation Menu!")
        user_choice=0
        while(user_choice!=7):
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

    def delete_reservation():
        #remove from json file
        #and delete from list or remove from json file

    
