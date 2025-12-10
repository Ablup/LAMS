# Author: Noah Gregie
#Declartion of the asset class
#date: 10/28/25
#Supported User Stories:
#   E4-UR-01
#   E4-UR-02
#   E4-UR-03

from classes.Alert import Alert
from pathlib import Path
alerter = Alert()

import json

DATA_FILE = Path(__file__).parent.parent / "data" / "assets.json"

#Edits the asset json
def save_asset_to_JSON(assets):
    
    try: 
        with open (DATA_FILE,"w") as f:

            json.dump(assets,f,default=vars,indent=4)

    except Exception: 
        print("Error saving")        

#turns a json with assets into a list with assets.
def parse_asset_JSON():
    loaded_assets = []
    try: 
        with open(DATA_FILE,"r") as f:
            data = json.load(f)   

        for item in data:
            new_asset = Asset(item['asset_id'],item['asset_name'],item['asset_status'],item['asset_type']
                          ,item['asset_location'],item['asset_quantity'],item['asset_description'])

    
            new_asset.asset_threshold = item.get('asset_threshold',0)
            new_asset.maintenance_reason = item.get('maintenance_reason',"")
            new_asset.return_date = item.get('return_date',"")

            loaded_assets.append(new_asset)

    except FileNotFoundError:
        print(f"JSON File '{DATA_FILE}' Not Found.")
        return None
    
    
    return loaded_assets

class Asset:
    #the following variables were private in C++
    asset_id=None
    asset_name=None 
    asset_status=None 
    asset_type=None
    asset_location=None
    asset_quantity=None
    asset_threshold=None
    asset_description=None
    

    #constructor
    def __init__(self,asset_id,asset_name,asset_status,asset_type,asset_location,asset_quantity,asset_description):
        self.asset_id=asset_id
        self.asset_name=asset_name
        self.asset_status=asset_status
        self.asset_type=asset_type
        self.asset_location=asset_location
        self.asset_quantity= int(asset_quantity)
        self.asset_description=asset_description
        self.asset_threshold=0
        self.reservation_end_datetimes=[]


     #Checks whether the asset is available for use
    #Returns true if the status is available and false otherwise
    def get_availability(self)->bool:
        if(self.asset_status == "Available"):
            return True
        
        return False
    #Logs a maintence event when a asset is updated
    #param: the date the maintence was preformed
    def log_maintenance(self, data):
        pass
    #Getters
    def get_asset_id(self)->str:
        return self.asset_id
    
    def get_asset_name(self)->str:
        return self.asset_name
        
    def get_status(self)->str:
        return self.asset_status
    
    def get_location(self)->str:
        return self.asset_location
    
    def get_type(self)->str:
        return self.asset_type

    def get_quantity(self)->str:
        return str(self.asset_quantity)
    
    def get_threshold(self)->str:
        return str(self.asset_threshold)  
    
    def get_description(self)->str:
        return str(self.asset_description)

    def change_threshold(self,threshold):
        self.asset_threshold=threshold  

    def is_low_stock(self)->bool:
        return int(self.asset_quantity)< int(self.asset_threshold) 

    def update_status(self,new_status):
        self.asset_status=new_status   
        
    def set_reservation_end(self,reservation_end_date):
        self.reservation_end_datetimes.append(reservation_end_date)


    #group of functions to help with reservations
    def get_end_datetimes(self):
        return self.reservation_end_datetimes


    @staticmethod
    def remove_unreservable_assets(assets):
        for a in assets[:]:
            if a.get_status()=="Out of Service" or a.get_status() == "Reserved":
                assets.remove(a)
            elif int(a.get_quantity())==0:
                assets.remove(a)
    @staticmethod
    def does_asset_exist(assets,asset_name):
        for a in assets:
            if a.get_asset_name()==asset_name:
                return True
        return False
    @staticmethod
    def remove_already_booked(assets,asset_name):
        for a in assets:
            if a.get_asset_name()==asset_name:
                assets.remove(a)          
    @staticmethod
    def does_asset_exist(assets,asset_name):
        for a in assets:
            if a.get_asset_name()==asset_name:
                return True
        return False
    @staticmethod
    def get_booked_asset(assets,asset_name):
        for a in assets:
            if a.get_asset_name()==asset_name:
                return a
    @staticmethod            
    def asset_reservation_date_checker(booked_assets,start_datetime):
        for a in booked_assets:
            if a.get_status()=="Out of Service" or a.get_status=="Reserved":
                return False
        return True 
    @staticmethod    
    def change_status_and_end_datetimes(assets, booked_assets, end_datetime, quantities_list):
        quantity_idx = 0

        for a in booked_assets:
            for b in assets:
                if b.get_asset_name() == a.get_asset_name():

                    b.set_reservation_end(end_datetime.strftime("%Y-%m-%d %H:%M:%S"))

                    # restore correctly
                    b.restore_quantity(-quantities_list[quantity_idx])

                    quantity_idx += 1

                    b.is_low_stock()

                    if b.get_quantity() == "0":
                        b.update_status("Reserved")

                    break  # <<< FIX: prevents index overflow

        save_asset_to_JSON(assets)
    @staticmethod
    # Remove a reservation end datetime when reservation is canceled
    def remove_reservation_end(self, reservation_end):
            if hasattr(self, 'reservation_end_datetimes'):
                if reservation_end in self.reservation_end_datetimes:
                    self.reservation_end_datetimes.remove(reservation_end)
                # If no more active reservations, set status back to Available
                if not self.reservation_end_datetimes and self.asset_type != "Consumable":
                    self.update_status("Available")
    
        # Restore consumable quantity when a reservation is canceled
    def restore_quantity(self, quantity):
                self.asset_quantity += quantity
                if self.get_status()=="Reserved" and self.get_quantity()>0:
                    self.update_status("Available")
                if self.asset_quantity > self.asset_threshold:
                    # Optionally reset alerts or status
                    pass
    

    #Methods:


    #Adds a asset to the system.
    #Parms: Location of the asset
def add_asset(assets,role):

    if role != "Lab Asset Manager":
        print("Permission Denied!")
        return

    id=input("Enter Asset ID: ")
    name=input("Enter Asset Name: ")
    status=input("Enter Status: ")
    location=input("Enter Asset Location: ")
    quantity_num=input("Enter quatity: ")
    asset_type = input("Enter Asset Type: ")
    description = input("Enter Asset Description: ")

    newAsset = Asset(id, name, status, asset_type, location, quantity_num, description)
    assets.append(newAsset)
    save_asset_to_JSON(assets)
    
    print("Asset added successfully!")

#Delets an asset from the database
def delete_asset(assets,role):
    if role != "Lab Asset Manager":
        print("Permission Denied!")
        return


    del_asset = input("Which Asset do you want to delete?(Enter ID): ")
    is_found = False

    for a in assets:
            # Check if search term is in the asset name
            if del_asset in a.get_asset_id():
                assets.remove(a)
                is_found = True
                print("Deleted" + del_asset)
                save_asset_to_JSON(assets)
                break
    if(is_found == False):
       print("Could not find" + del_asset)            


#Allows an assets field to be edited 
def edit_asset(assets,role):

    if role != "Lab Asset Manager":
        print("Permission Denied!")
        return

    edit_asset = input("Which Asset do you want to edit?: ")
    is_found = False

    for a in assets:
            # Check if search term is in the asset name
            if edit_asset in a.get_asset_id():
                print("Editing asset: " + a.get_asset_name())

                print("Enter New Name:")
                a.asset_name = input()

                print("Enter New Status:")
                a.asset_status = input()

                print("Enter New Type:")
                a.asset_type = input()

                print("Enter New Location:")
                a.asset_location = input()

                print("Enter New Quantity:")
                a.asset_quantity = int(input()) 

                print ("Enter New Description: ")
                a.asset_description = input()

                print("Asset updated successfully.")
                save_asset_to_JSON(assets)
                break
    if(is_found == False):
       print("Could not find" + edit_asset)          

#Lists all assets in the database
def list_assets(assets):
    if not assets:
        print("No assets in inventory")
        return
    
    print("--- Asset Inventory ---")

    for a in assets:
        print("--------------------------------------")
        print("ID: " + a.get_asset_id())
        print("Name: "+a.get_asset_name())
        print("Status: "+a.get_status())
        print("Location: "+a.get_location())
        print("Type: "+a.get_type())
        print("Quantity: "+a.get_quantity())
        print("Threshold: "+a.get_threshold())
        print("Description: "+a.get_description())
        print("---------------------------------------")

        if a.is_low_stock():
            alerter.send_low_alert(a.get_asset_name())

#prints out options for asset mangament 
def print_inventory_menu():
    print("--- Inventory Menu ---")
    print("1. Add Asset")
    print("2. List Assets")
    print("3. Update Status")
    print("4. Set thresold")
    print("5. Search Assets")
    print("6. Edit Asset")
    print("7. Delete Asset")
    print("8. Exit")
    user_choice=input("Enter your choice: ")

    try:
        return int(user_choice)
    except ValueError:
        return 0

#Searches through assets using Id. Also provides search by filtering
def search_assets(assets):
    try:
        print("Do you want to search for asset (1) or filter by category(2)? ", end="")
        user_input = int(input())
    except ValueError:
        print("Invalid input.")
        return

    #Searching for a asset
    if user_input == 1:
        search_term = input("Enter in search term: ")
        is_found = False

        for a in assets:
            # Check if search term is in the asset name
            if search_term in a.get_asset_name():
                is_found = True
                print("ID:       " + str(a.get_asset_id()))
                print("Name:     " + a.get_asset_name())
                print("Description:     "+ a.get_description())
                print("Status:   " + a.get_status())
                print("Location: " + a.get_location())
                print("-----------------------------")
        
        if not is_found:
            print("Could not find a asset with the name " + search_term)

    #Searching by filtering
    elif user_input == 2:
        print("What do you want to filter by?: ")
        print("1.Filter by category")
        print("2.Filter by Status")
        
        try:
            filter_choice = int(input())
        except ValueError:
            return

        #filtering by category
        if filter_choice == 1:
            user_category = input("What type do you want to sort by? (software, equipment): ")
            is_found_category = False
            
            for a in assets:
                if user_category in a.get_type():
                    print("ID:       " + str(a.get_asset_id()))
                    print("Name:     " + a.get_asset_name())
                    print("Description:     "+ a.get_description())
                    print("Status:   " + a.get_status())
                    print("Location: " + a.get_location())
                    print("-----------------------------")
                    is_found_category = True
            
            if not is_found_category:
                print("Could not find any assets with type " + user_category)

        #filtering by Status
        elif filter_choice == 2:
            print("Which status do you want to sort by?: ")
            print("Reserved, Available, Out of Service")
            user_status = input()
            is_found_status = False

            for a in assets:
                if user_status in a.get_status():
                    print("ID:       " + str(a.get_asset_id()))
                    print("Name:     " + a.get_asset_name())
                    print("Description:     "+ a.get_description())
                    print("Status:   " + a.get_status())
                    print("Location: " + a.get_location())
                    print("-----------------------------")
                    is_found_status = True
            
            if not is_found_status:
                print("Could not find any assets matching the status " + user_status)
    else:
        print("Invalid Input!")

# Sets the threshold for a asset. If the quanitity is lower then the 
#threshold, then low stock is triggered
def set_threshold(assets,role):


    if role != "Lab Asset Manager":
        print("Permission Denied!")
        return

    id=None 
    threshold=None
    id=input("Enter Asset ID to set threshold:  ")
    threshold=input("Enter threshold value: ")

    for a in assets:
        if a.get_asset_id()==id:
            a.change_threshold(threshold)
            print(f"Threshold for asset {id} set to: {threshold}")
            return
        

#update the current status of the asset
#parms:the updated status string
def update_asset_status(assets, role):
    if role != "Lab Asset Manager":
        print("Permission Denied!")
        return
    
    while True:
        id = input("Enter Asset ID to update: ")

        asset = None
        for a in assets:
            if a.get_asset_id() == id:
                asset = a
                break

        if asset is None:
            print("Asset not found.")
            return

        print(f"\nChanging status of: {asset.asset_name}")
        print("1. Change Status to: Out of Service")
        print("2. Change Status to: Available")
        print("3. Back\n")

            
        try:
            new_status = int(input("Enter choice: "))
        except ValueError:
            print("Not a valid choice.")
            return
        
        #Out of Service
        if new_status == 1:
            reason = input("Enter reason: ")
            expected = input("Expected return date: ")
            asset.update_status("Out of Service")
            alerter.send_status_alert("Out of Service", reason, expected)
            print("Status updated successfully!")
            save_asset_to_JSON(assets)
            break
        
        #Available
        elif new_status == 2:
            asset.update_status("Available")
            alerter.send_status_alert("Running", asset.get_asset_name())
            print("Status updated successfully!")
            save_asset_to_JSON(assets)
            break
    
        elif new_status == 3:
            continue


#Handles the logic of the asset managment menu
def inventory_menu(assets,role):
    print("Welcome to inventory: ")
    user_choice=0

    while True:
        user_choice = print_inventory_menu()

        if user_choice == 1:
            add_asset(assets,role)
        elif user_choice == 2:
            list_assets(assets)
        elif user_choice == 3:
            update_asset_status(assets,role) 
        elif user_choice == 4:
            set_threshold(assets,role)
        elif user_choice == 5:
            search_assets(assets)
        elif user_choice == 6:
            edit_asset(assets,role)
        elif user_choice == 7:
            delete_asset(assets,role)
        elif user_choice == 8:
            print("Exiting...")
            break
        else:
            print("Invalid selection, please try again.")
        
      



