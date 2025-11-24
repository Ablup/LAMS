# Author: Noah Gregie
#Declartion of the asset class
#date: 10/28/25
#Supported User Stories:
#   E4-UR-01
#   E4-UR-02
#   E4-UR-03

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
        self.asset_quantity=asset_quantity
        self.asset_threshold=0

    #Methods:


    #Adds a asset to the system.
    #Parms: Location of the asset
    def add_asset(assets):
        id=input("Enter Asset ID: ")
        name=input("Enter Asset Name: ")
        status=input("Enter Status: ")
        location=input("Enter Asset Location: ")
        quantity_num=input("Enter quatity")

        newAsset=Asset(id,name,location,type,quantity_num)
        assets.append(newAsset)
        print("Asset added successfully!")


    
    #prints out the menu to select what to do:
    def change_threshold(self,threshold):
        self.asset_threshold=threshold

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

            if a.is_low_stock:
                print("Status: LOW STOCK")
                print("-----------------------------")

    def print_menu():
        print("--- Inventory Menu ---")
        print("1. Add Asset")
        print("2. List Assets")
        print("3. Update Status")
        print("4. Set thresold")
        print("5. Exit")
        user_choice=input("Enter your choice: ")

        return user_choice
    
    def set_threshold(assets):
        id=None 
        threshold=None
        id=input("Enter Asset ID to set threshold:  ")
        threshold=input("Enter threshold value: ")

        for a in assets:
            if a.get_asset_id()==id:
                a.change_threshold(threshold)
                print("Threshold for asset "+id+" set to "+ threshold+)
                return
            
    def is_low_stock(self)->bool:
        return self.asset_quantity< self.asset_threshold
    

    
    #update the current status of the asset
    #parms:the updated status string
    def update_asset_status(assets):
        id=input("Enter Asset ID to update: ")
        new_status=input("Enter new status: ")
        for a in assets:
            if a.get_asset_id()==id:
                a.update_status(new_status)
                print("Status for "+id+" updated to '"+new_status+"'.")


    def update_status(self,new_status):
        self.asset_status=new_status
        
    #Checks whether the asset is available for use
    #Returns true if the status is available and false otherwise
    def get_availability():

    #Logs a maintence event when a asset is updated
    #param: the date the maintence was preformed
    def logMaintenance(data):
    
    #Getters
    def get_asset_id(self)->str:
        return self.asset_id
    
    def get_asset_name(self)->str:
        return self.asset_name
        
    def get_status(self)->str:
        return self.asset_status
    
    def get_location(self)->str:
        return self.asset_type
    
    def get_type(self)->str:
        return self.asset_type

    def get_quantity(self)->str:
        return self.asset_quantity
    
    def get_threshold(self)->str:
        return self.asset_threshold
    
    def inventory_menu(assets):
        print("Welcome to inventory: ")
        user_choice=0

        while(user_choice != 5):
            user_choice=Asset.print_menu()

            if user_choice == 1:
                Asset.add_asset(assets)

            if user_choice == 2:
                Asset.list_assets(assets)

            if user_choice == 3:
                Asset.update_status(assets)
            
            if user_choice == 4:
                Asset.set_threshold(assets)
                

            


            


        
    
   


    






    


    