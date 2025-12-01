# Author: Noah Gregie
#Declartion of the asset class
#date: 10/28/25
#Supported User Stories:
#   E4-UR-01
#   E4-UR-02
#   E4-UR-03

from Alert import Alert
alerter = Alert()


class Asset:
    #the following variables were private in C++
    asset_id=None
    asset_name=None 
    asset_status=None 
    asset_type=None
    asset_location=None
    asset_quantity=None
    asset_threshold=None

    #constructor
    def __init__(self,asset_id,asset_name,asset_status,asset_type,asset_location,asset_quantity):
        self.asset_id=asset_id
        self.asset_name=asset_name
        self.asset_status=asset_status
        self.asset_type=asset_type
        self.asset_location=asset_location
        self.asset_quantity= int(asset_quantity)
        self.asset_threshold=0


     #Checks whether the asset is available for use
    #Returns true if the status is available and false otherwise
    def get_availability(self):
        pass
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

    def change_threshold(self,threshold):
        self.asset_threshold=threshold  

    def is_low_stock(self)->bool:
        return self.asset_quantity< self.asset_threshold 

    def update_status(self,new_status):
        self.asset_status=new_status   

    #Methods:


    #Adds a asset to the system.
    #Parms: Location of the asset
def add_asset(assets):
    id=input("Enter Asset ID: ")
    name=input("Enter Asset Name: ")
    status=input("Enter Status: ")
    location=input("Enter Asset Location: ")
    quantity_num=input("Enter quatity: ")
    asset_type = input("Enter Asset Type: ")

    newAsset = Asset(id, name, status, asset_type, location, quantity_num)
    assets.append(newAsset)
    print("Asset added successfully!")


    
#prints out the menu to select what to do:


def list_assets(assets):
    if not assets:
        print("No assets in inventory")
        return
    
    print("--- Asset Inventory ---")

    for a in assets:
        print("ID: " + a.get_asset_id())
        print("Name: "+a.get_asset_name())
        print("Status: "+a.get_status())
        print("Location: "+a.get_location())
        print("Type: "+a.get_type())
        print("Quantity: "+a.get_quantity())
        print("Threshold: "+a.get_threshold())

        if a.is_low_stock():
            alerter.alert_type("low", a.get_asset_name())


def print_menu():
    print("--- Inventory Menu ---")
    print("1. Add Asset")
    print("2. List Assets")
    print("3. Update Status")
    print("4. Set thresold")
    print("6. Search Assets")
    print("7. Exit")
    user_choice=int(input("Enter your choice: "))

    try:
        return int(user_choice)
    except ValueError:
        return 0


def search_assets(assets):
    try:
        print("Do you want to search for asset (1) or filter by category(2)? ", end="")
        user_input = int(input())
    except ValueError:
        print("Invalid input.")
        return

    if user_input == 1:
        search_term = input("Enter in search term: ")
        is_found = False

        for a in assets:
            # Check if search term is in the asset name
            if search_term in a.get_asset_name():
                is_found = True
                print(f"ID:       {a.get_asset_id()}")
                print(f"Name:     {a.get_asset_name()}")
                print(f"Status:   {a.get_status()}")
                print(f"Location: {a.get_location()}")
                print("-----------------------------")
        
        if not is_found:
            print(f"Could not find a asset with the name {search_term}.")

    elif user_input == 2:
        print("What do you want to filter by?: ")
        print("1.Filter by category")
        print("2.Filter by Status")
        
        try:
            filter_choice = int(input())
        except ValueError:
            return

        if filter_choice == 1:
            user_category = input("What type do you want to sort by? (software, equipment): ")
            is_found_category = False
            
            for a in assets:
                if user_category in a.get_type():
                    print(f"ID:       {a.get_asset_id()}")
                    print(f"Name:     {a.get_asset_name()}")
                    print(f"Status:   {a.get_status()}")
                    print(f"Location: {a.get_location()}")
                    print("-----------------------------")
                    is_found_category = True
            
            if not is_found_category:
                print(f"Could not find any assets with type {user_category}")

        elif filter_choice == 2:
            print("Which status do you want to sort by?: ")
            print("Reserved, Available, Out of Service")
            user_status = input()
            is_found_status = False

            for a in assets:
                if user_status in a.get_status():
                    print(f"ID:       {a.get_asset_id()}")
                    print(f"Name:     {a.get_asset_name()}")
                    print(f"Status:   {a.get_status()}")
                    print(f"Location: {a.get_location()}")
                    print("-----------------------------")
                    is_found_status = True
            
            if not is_found_status:
                print(f"Could not find any assets matching the status {user_status}")
    else:
        print("Invalid Input!")
def set_threshold(assets):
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

        if new_status == 1:
            reason = input("Enter reason: ")
            expected = input("Expected return date: ")
            asset.update_status("Out of Service")
            alerter.alert_type("Out of Service", reason, expected)
            print("Status updated successfully!")
            break

        elif new_status == 2:
            asset.update_status("Available")
            alerter.alert_type("Running", asset.get_asset_name())
            print("Status updated successfully!")
            break
    
        elif new_status == 3:
            continue


def inventory_menu(assets):
    print("Welcome to inventory: ")
    user_choice=0

    while(user_choice != 6):
        user_choice=Asset.print_menu()

        if user_choice == 1:
            Asset.add_asset(assets)

        if user_choice == 2:
            Asset.list_assets(assets)

        if user_choice == 3:
            Asset.update_status(assets)
        
        if user_choice == 4:
            Asset.set_threshold(assets)
                

if __name__ == "__main__":
    assets = [
        Asset("A1", "Microscope", "Available", "Equipment", "Lab 1", 5),
        Asset("A2", "3D Printer", "Out of Service", "Equipment", "Lab 2", 1)
    ]

    print("\n--- TEST 1: Update A1 → Out of Service ---")
    print("INPUTS to type:")
    print("  A1")
    print("  1")
    print("  Lens cracked")
    print("  March 10\n")
    update_asset_status(assets, "Lab Asset Manager")
    print("Updated Status:", assets[0].get_status())
    print()

    print("\n--- TEST 2: Update A2 → Available ---")
    print("INPUTS to type:")
    print("  A2")
    print("  2\n")
    update_asset_status(assets, "Lab Asset Manager")
    print("Updated Status:", assets[1].get_status())
    print()

    print("\n--- TEST 3: Invalid ID ---")
    print("INPUTS to type:")
    print("  XYZ999\n")
    update_asset_status(assets, "Lab Asset Manager")
    print()

    print("\n--- TEST 4: Non-manager attempts update ---")
    update_asset_status(assets, "Research Student")
    print()

    print("\n--- TEST 5: Back Option ---")
    print("INPUTS to type:")
    print("  A1")
    print("  3\n")
    update_asset_status(assets, "Lab Asset Manager")
    print()

    print("\n===== END OF update_asset_status() ALERT TESTS =====\n")