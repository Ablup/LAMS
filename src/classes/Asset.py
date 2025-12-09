# Author: Noah Gregie
# Editor: Ethan Short
# Declaration of the asset class
# date: 12/04/25
# Supported User Stories:
#   E4-UR-01, E4-UR-02, E4-UR-03

import json
import csv
from pathlib import Path
from datetime import datetime
from .Alert import Alert

# Initialize Alert System
alerter = Alert()

# Define Path relative to this file
DATA_FILE = Path(__file__).parent.parent / "data" / "assets.json"
CSV_FILE = Path(__file__).parent.parent / "data" / "asset_export.csv"
# ---- [Persistence Layer] ----

def save_asset_to_JSON(assets):
    """Saves the list of Asset objects back to the JSON file."""
    try:
        with open(DATA_FILE, "w") as f:
            # default=vars converts the object __dict__ to JSON automatically
            json.dump(assets, f, default=vars, indent=4)
    except Exception as e:
        print(f"Error saving data: {e}")


def parse_asset_JSON():
    """Loads JSON data and converts it into a list of Asset objects."""
    loaded_assets = []
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)

        for item in data:
            new_asset = Asset(
                item["asset_id"],
                item["asset_name"],
                item["asset_status"],
                item["asset_type"],
                item["asset_location"],
                item["asset_threshold"],
                item["asset_quantity"],
                item["asset_description"],
            )
            # Restore optional fields safely
            new_asset.maintenance_reason = item.get("maintenance_reason", "")
            new_asset.return_date = item.get("return_date", "")

            # Load reservations if they exist, otherwise empty list
            new_asset.reservation_end_datetimes = item.get(
                "reservation_end_datetimes", []
            )

            loaded_assets.append(new_asset)

    except FileNotFoundError:
        print(f"JSON File '{DATA_FILE}' Not Found. Starting empty.")
        return []
    except json.JSONDecodeError:
        print(f"Error: '{DATA_FILE}' is corrupted.")
        return []

    return loaded_assets


# ---- [Asset Class Definition] ----


class Asset:
    def __init__(
        self,
        asset_id,
        asset_name,
        asset_status,
        asset_type,
        asset_location,
        asset_threshold,
        asset_quantity,
        asset_description,
    ):
        self.asset_id = str(asset_id)  # Ensure ID is string for comparison
        self.asset_name = asset_name
        self.asset_status = asset_status
        self.asset_type = asset_type
        self.asset_location = asset_location
        self.asset_quantity = int(asset_quantity)
        self.asset_description = asset_description
        self.asset_threshold = int(asset_threshold)
        self.reservation_end_datetimes = []
        self.maintenance_reason = ""
        self.return_date = ""

    # --- Getters ---
    def get_asset_id(self) -> str:
        return self.asset_id

    def get_asset_name(self) -> str:
        return self.asset_name

    def get_status(self) -> str:
        return self.asset_status

    def get_location(self) -> str:
        return self.asset_location

    def get_type(self) -> str:
        return self.asset_type

    def get_quantity(self) -> int:
        return self.asset_quantity
    
    def get_quantity_string(self) -> str:
        return str(self.asset_quantity)

    def get_threshold(self) -> str:
        return str(self.asset_threshold)

    def get_description(self) -> str:
        return self.asset_description

    def get_end_datetimes(self):
        return self.reservation_end_datetimes

    # --- Logic Methods ---
    def is_low_stock(self) -> bool:
        return self.asset_quantity < int(self.asset_threshold)

    def change_threshold(self, threshold):
        self.asset_threshold = int(threshold)

    def update_status(self, new_status,reason="", return_date=""):
        self.asset_status = new_status
        self.maintenance_reason = reason
        self.return_date = return_date

    def set_reservation_end(self, reservation_end_date):
        self.reservation_end_datetimes.append(reservation_end_date)

    def subtract_quantity(self, amount):
        self.asset_quantity -= amount

    def check_expiry(self)->bool:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        changed = False

        for date_str in self.reservation_end_datetimes[:]:
            if date_str < now:
                self.reservation_end_datetimes.remove(date_str)
                changed = True

        if not self.reservation_end_datetimes and self.asset_type != "Consumable":
            if self.asset_status != "Available" and self.asset_type != "Out of Service":
                self.update_status("Available")
                changed = True

        return changed      

    def restore_quantity(self, quantity):
        if self.asset_type == "Consumable":
            self.asset_quantity += quantity

    def remove_reservation_end(self, reservation_end):
        if reservation_end in self.reservation_end_datetimes:
            self.reservation_end_datetimes.remove(reservation_end)
            # If no active reservations and not consumable, auto-release
            if not self.reservation_end_datetimes and self.asset_type != "Consumable":
                self.update_status("Available")

    # --- Static Helpers ---
    @staticmethod
    def get_booked_asset(assets, asset_name):
        for a in assets:
            if a.get_asset_name() == asset_name:
                return a
        return None

    @staticmethod
    def remove_unreservable_assets(assets):
        # Create a copy [:] to safely remove items while iterating
        for a in assets[:]:
            if a.get_status() in ["Out of Service", "Reserved"]:
                assets.remove(a)
            elif a.get_quantity() <= 0:
                assets.remove(a)

    @staticmethod
    def does_asset_exist(assets, asset_name):
        for a in assets:
            if a.get_asset_name() == asset_name:
                return True
        return False

    @staticmethod
    def remove_already_booked(assets, asset_name):
        for a in assets:
            if a.get_asset_name() == asset_name:
                assets.remove(a)

    @staticmethod
    def asset_reservation_date_checker(booked_assets, start_datetime):
        for a in booked_assets:
            for t in a.get_end_datetimes():
                if t > start_datetime.strftime("%Y-%m-%d %H:%M:%S"):
                    return False
        return True

    @staticmethod
    def change_status_and_end_datetimes(
        assets, booked_assets, end_datetime, quantities_list
    ):
        consumable_idx = 0
        for booked in booked_assets:
            # Find the original asset in the main list
            for original in assets:
                if original.get_asset_id() == booked.get_asset_id():
                    if original.get_type() == "Consumable":
                        original.subtract_quantity(quantities_list[consumable_idx])
                        consumable_idx += 1
                        if original.is_low_stock():
                            alerter.send_low_alert(original.get_asset_name())
                    else:
                        original.update_status("Reserved")
                        original.set_reservation_end(
                            end_datetime.strftime("%Y-%m-%d %H:%M:%S")
                        )
        save_asset_to_JSON(assets)


# ---- [Management Functions] ----


def clean_inventory(assets):

    updated = False
    for a in assets:
        if a.check_expiry():
            updated = True

    if updated:
        save_asset_to_JSON(assets)

def check_for_input(input):

    if(input == ""):
        print(f"\n[ERROR] Please enter a input ")
        return 0
    else:
        return 1


def add_asset(assets, role):
    if role != "Lab Asset Manager":
        alerter.permission_denied_alert(role)
        return

    print("\n--- Add New Asset ---")
    while True:
        while True:
            id = input("Enter Asset ID: ").strip()

            if(check_for_input(id)):
                break
            

        id_exists = False
        for a in assets:
            if a.get_asset_id() == id:
                id_exists = True
                break
        if id_exists:
            print(f"\n[ERROR] Asset ID '{id}' already exists. Please enter a unique ID.\n")
           
        else:
           
            break
    while True:
        name=input("Enter Asset Name: ")
        if(check_for_input(name)):
            break

    valid_statuses = ["Available", "Reserved", "Out of Service"]
    while True:
        print(f"Options: {', '.join(valid_statuses)}")
        while True:
            status_input = input("Enter Status: ").strip()
            if(check_for_input(status_input)):
                break
        
        if status_input.lower() == "available":
            status = "Available"
            break
        elif status_input.lower() == "reserved":
            status = "Reserved"
            break
        elif status_input.lower() == "out of service":
            status = "Out of Service"
            break
        elif status_input in valid_statuses:
            status = status_input
            break
        else:
            print("Error: Invalid status.")
    while True:              
        location=input("Enter Asset Location: ")
        if(check_for_input(location)):
            break

    while True:
        q_input = input("Enter Threshold: ").strip()
        try:
            threshold_num = int(q_input)
            if threshold_num < 0:
                print("Error: threshold cannot be negative.")
            else:
                break
        except ValueError:
            print("[Error] Invalid input. Please enter a Integer")        


    while True:
        q_input = input("Enter Quantity: ").strip()
        try:
            quantity_num = int(q_input)
            if quantity_num < 0:
                print("Error: Quantity cannot be negative.")
            else:
                break
        except ValueError:
            print("[Error] Invalid input. Please enter a Integer")

    valid_types = ["Equipment", "Software", "Consumable", "Non-consumable"]
    
    while True:
        print(f"Asset Types: {', '.join(valid_types)}")
        type_input = input("Enter Asset Type: ").strip()
        
        status_input = type_input.lower()
        
        if status_input == "consumable":
            asset_type = "Consumable" 
            break
        elif status_input == "non-consumable" or status_input == "non consumable":
            asset_type = "Non-consumable"
            break
        elif status_input == "software":
            asset_type = "Software"
            break
        elif status_input == "equipment":
            asset_type = "Equipment"
            break
        else:
            print("[ERROR] Invalid type. Please type exactly one of the options above.\n")

    while True:
        description = input("Enter Asset Description: ")
        if(check_for_input(description)):
         break

    newAsset = Asset(
        id, name, status, asset_type, location, threshold_num, quantity_num, description
    )
    assets.append(newAsset)
    save_asset_to_JSON(assets)
    print("✅ Asset added successfully!")


def delete_asset(assets, role):
    if role != "Lab Asset Manager":
        alerter.permission_denied_alert(role)
        return

    target_id = input("Enter ID of Asset to delete: ").strip()

    found = False
    for a in assets:
        # Use Exact Match '==' instead of 'in'
        if a.get_asset_id() == target_id:
            assets.remove(a)
            found = True
            print(f"🗑️ Deleted asset: {a.get_asset_name()}")
            save_asset_to_JSON(assets)
            break

    if not found:
        print(f"❌ Asset ID '{target_id}' not found.")


def edit_asset(assets, role):
    if role != "Lab Asset Manager":
        alerter.permission_denied_alert(role)
        return

    print("\n--- Edit Asset ---")
    # Helper list
    for a in assets:
        print(f"[{a.get_asset_id()}] {a.get_asset_name()}")

    target_id = input("\nEnter the ID of the Asset to edit: ").strip()

    target_asset = None
    for a in assets:
        if a.get_asset_id() == target_id:
            target_asset = a
            break

    if not target_asset:
        print(f"❌ Asset ID '{target_id}' not found.")
        return

    print(
        f"Editing: {target_asset.get_asset_name()} (Press Enter to keep current value)"
    )

    # Robust Editing: Keep old value if input is empty
    new_name = input(f"Name [{target_asset.asset_name}]: ").strip()
    if new_name:
        target_asset.asset_name = new_name

    valid_types = ["Equipment", "Software", "Consumable", "Non-consumable"]
    while True:
        prompt = f"Type [{target_asset.asset_type}] ({', '.join(valid_types)}): "
        type_input = input(prompt).strip()
        if not type_input: break # Keep old value

        t_lower = type_input.lower()
        if t_lower == "consumable":
            target_asset.asset_type = "Consumable"
            break
        elif t_lower == "non-consumable" or t_lower == "non consumable":
            target_asset.asset_type = "Non-consumable"
            break
        elif t_lower == "software":
            target_asset.asset_type = "Software"
            break
        elif t_lower == "equipment":
            target_asset.asset_type = "Equipment"
            break
        else:
            print("❌[ERROR] Invalid type.")

    new_loc = input(f"Location [{target_asset.asset_location}]: ").strip()
    if new_loc:
        target_asset.asset_location = new_loc

    while True:
        new_qty = input(f"Quantity [{target_asset.asset_quantity}]: ").strip()
        if not new_qty: break # Keep old value
        try:
            val = int(new_qty)
            if val < 0: print("Cannot be negative.")
            else:
                target_asset.asset_quantity = val
                break
        except ValueError:
            print("❌[Error]Invalid number.")

    new_desc = input(f"Description [{target_asset.asset_description}]: ").strip()
    if new_desc:
        target_asset.asset_description = new_desc

    print("✅ Asset updated successfully.")
    save_asset_to_JSON(assets)


def csv_export(assets):
    try:
        low_stock_count = 0
        with open(CSV_FILE,'w', newline='')as csvfile:
            writer = csv.writer(csvfile)
            for a in assets:
                if(a.is_low_stock()):
                    writer.writerow(["ID: " + a.get_asset_id()])
                    writer.writerow  (["Name: "+a.get_asset_name()])
                    writer.writerow (["Status: "+a.get_status()])
                    writer.writerow (["Location: "+a.get_location()])
                    writer.writerow (["Type: "+a.get_type()])
                    writer.writerow  (["Quantity: "+a.get_quantity_string()])
                    writer.writerow  (["Threshold: "+a.get_threshold()])
                    writer.writerow  (["Description: "+a.get_description()])
                    writer.writerow  (["---------------------------------------"])
                    low_stock_count +=1
            if low_stock_count > 0:   
                print(f"\n[SYSTEM] Low stock export saved ")    
    except Exception as e:
        print(f"[ERROR] Could not export CSV: {e}")


def list_assets(assets):
    if not assets:
        print("Inventory is empty.")
        return

    low_stock_found = False # Track for CSV export
    print(f"\n--- Asset Inventory ({len(assets)} items) ---")
    for a in assets:
        print("-" * 40)
        print(f"ID:          {a.get_asset_id()}")
        print(f"Name:        {a.get_asset_name()}")
        print(f"Status:      {a.get_status()}")
        print(f"Location:    {a.get_location()}")
        print(f"Threshold:   {a.get_threshold()}")
        print(f"Quantity:    {a.get_quantity()}")
        print(f"Description: {a.get_description()}")


        if a.get_status() == "Out of Service":
            print(f"Maint. Reason:   {a.maintenance_reason}")
            print(f"Expected Return: {a.return_date}")

        if a.is_low_stock():
            alerter.send_low_alert(a.get_threshold())
            low_stock_found = True

    if low_stock_found:
             csv_export(assets)    


def search_assets(assets):
    print("\nSearch Mode:")
    print("1. Search by Name")
    print("2. Filter by Category")
    print("3. Filter by Status")

    try:
        mode = int(input("Select mode: "))
    except ValueError:
        return

    found_any = False

    if mode == 1:
        term = input("Enter Search Term: ").lower()
        for a in assets:
            if term in a.get_asset_name().lower():
                print(f"[{a.get_asset_id()}] {a.get_asset_name()} - {a.get_status()}")
                found_any = True
    elif mode == 2:
        cat = input("Enter Category (Software/Equipment): ").lower()
        for a in assets:
            if cat == a.get_type().lower():
                print(f"[{a.get_asset_id()}] {a.get_asset_name()} - {a.get_status()}")
                found_any = True
    elif mode == 3:
        stat = input("Enter Status (Available/Reserved): ").lower()
        for a in assets:
            if stat == a.get_status().lower():
                print(f"[{a.get_asset_id()}] {a.get_asset_name()} - {a.get_status()}")
                found_any = True

    if not found_any:
        print("No matches found.")


def set_threshold(assets, role):
    if role != "Lab Asset Manager":
        alerter.permission_denied_alert(role)
        return

    target_id = input("Enter Asset ID: ").strip()
    for a in assets:
        if a.get_asset_id() == target_id:
            val = input("Enter Min Quantity Threshold: ")
            a.change_threshold(val)
            print("Threshold Updated.")
            save_asset_to_JSON(assets)
            return
    print("Asset not found.")


def update_asset_status(assets, role):
    if role != "Lab Asset Manager":
        alerter.permission_denied_alert(role)
        return

    # Helper list
    for a in assets:
        print(f"[{a.get_asset_id()}] {a.get_asset_name()}")

    target_id = input("Enter Asset ID: ").strip()
    for a in assets:
        if a.get_asset_id() == target_id:
            print(f"Current Status: {a.get_status()}")
            print("1. Set Out of Service")
            print("2. Set Available")

            choice = input("Choice: ")
            if choice == "1":
                reason = input("Reason: ")
                date = input("Expected Return (YYYY-MM-DD): ")
                a.update_status("Out of Service")
                a.maintenance_reason = reason
                a.return_date = date
                alerter.send_status_alert("Out of Service", reason, date)
            elif choice == "2":
                a.update_status("Available")
                a.maintenance_reason = ""
                a.return_date = ""
                alerter.send_status_alert("Restored", "Available")

            save_asset_to_JSON(assets)
            return
    print("Asset not found.")


# ---- [Main Menu] ----


def inventory_menu(assets, role):
     
    
    while True:
        #changes expired assets status to available. 
        clean_inventory(assets)
        
        print("\n=== Inventory Management ===")
        print("1. Add Asset")
        print("2. List Assets")
        print("3. Edit Asset")
        print("4. Delete Asset")
        print("5. Search/Filter")
        print("6. Update Status (Maintenance)")
        print("7. Set Low Stock Threshold")
        print("8. Back to Main Menu")

        choice = input("Select: ").strip()
        clean_inventory(assets)
        if choice == "1":
            add_asset(assets, role)
        elif choice == "2":
            list_assets(assets)
        elif choice == "3":
            edit_asset(assets, role)
        elif choice == "4":
            delete_asset(assets, role)
        elif choice == "5":
            search_assets(assets)
        elif choice == "6":
            update_asset_status(assets, role)
        elif choice == "7":
            set_threshold(assets, role)
        elif choice == "8":
            break
        else:
            print("Invalid option.")
