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
    def __init__(self,asset_id,asset_name,asset_status,asset_type,asset_location,asset_quantity,asset_threshold):
        self.asset_id=asset_id
        self.asset_name=asset_name
        self.asset_status=asset_status
        self.asset_type=asset_type
        self.asset_location=asset_location
        self.asset_quantity=asset_quantity
        self.asset_threshold=asset_threshold
        
    #Methods:

    #Adds a asset to the system.
    #Parms: Location of the asset
    def add_asset(assets):
    
    #prints out the menu to select what to do:
    def change_threshold(threshold):
    def list_assets(assets):
    def print_menu()->int:
    def set_threshold(assets):
    def is_low_stock()->bool:
    
    #update the current status of the asset
    #parms:the updated status string
    def update_asset_status(assets):
    def update_status(new_status):

    #update the current status of the asset
    #parms: The updated status string
    def update_asset_status(assets):
    
    def update_status(new_status)->bool:
    
    #Checks whether the asset is available for use
    #Returns true if the status is available and false otherwise
    def get_availability():

    #Logs a maintence event when a asset is updated
    #param: the date the maintence was preformed
    def logMaintenance(data)
    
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
    


    