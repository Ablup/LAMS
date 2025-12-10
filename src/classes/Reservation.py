# Author: Samuel Dressel
# Editor: Ethan Short
# Purpose: Handles creation, cancellation, and management of reservations,
#          fully integrated with logging system and asset updates.

import sys
from datetime import datetime

from classes.Asset import Asset, list_assets
from classes.Log import Log
from classes.User import User


class Reservation:
    # Class variables
    reservation_maker = None
    time_start = None
    time_end = None
    booked_assets = []

    def __init__(self, reservation_maker, time_start, time_end):
        self.reservation_maker = reservation_maker
        self.time_start = time_start
        self.time_end = time_end
        self.booked_assets = []
        self.consumable_quantities = [] # track consumable quantities per asset

    # --------------------------
    # Getters
    # --------------------------
    def get_reservation_maker(self):
        return self.reservation_maker

    def get_time_start(self):
        return self.time_start

    def get_time_end(self):
        return self.time_end

    # --------------------------
    # Setters
    # --------------------------
    def set_reservation_maker(self, user):
        self.reservation_maker = user

    def set_time_start(self, time_start):
        self.time_start = time_start

    def set_time_end(self, time_end):
        self.time_end = time_end

    def set_booked_assets(self, assets):
        self.booked_assets = assets

    # --------------------------
    # Print reservation details
    # --------------------------
    def print_reservation(self):
        print(f"Reservation Owner: {self.reservation_maker}")
        print(f"Reservation Start: {self.time_start}")
        print(f"Reservation End: {self.time_end}")

        if self.booked_assets:
            print("Booked Assets:")
            for a in self.booked_assets:
                name = a.get_asset_name()
                # Check if this asset has a specific quantity recorded
                if name in self.consumable_quantities:
                    qty = self.consumable_quantities[name]
                    print(f" - {name} (Qty: {qty})")
                else:
                    print(f" - {name}")
        else:
            print("No assets booked.")

    # --------------------------
    # Make a new reservation
    # --------------------------
    @staticmethod
    def make_reservation(user, assets, reservations):
        log = Log()
        current_datetime = datetime.now()
        temp_assets = assets.copy()
        booked_assets = []
        consumable_quantities = []

        list_assets(assets)
        break_loop=False
        while True:
            Asset.remove_unreservable_assets(temp_assets)
            user_asset_choice = input("Enter Name of Asset to be Booked (or press Enter to finish): ").strip()

            if not Asset.does_asset_exist(temp_assets, user_asset_choice):
                print("Asset doesn't exist or already booked or Out Of Service.")
                continue

            asset = Asset.get_booked_asset(assets, user_asset_choice)
            while True:
                try:
                    quantity = int(input(f"Enter quantity for {user_asset_choice} (1-{asset.get_quantity()}): "))
                    if 1 <= int(quantity) <= int(asset.get_quantity()):
                            consumable_quantities.append(quantity)
                            break
                    else:
                        print("Invalid quantity.")
                except ValueError:
                    print("Enter a valid number.")

            booked_assets.append(asset)
            if user.get_role()=="Research Student":
                break
            else:
                while True:
                    user_input3=input("Would you like to continue booking assets(1 for Yes or 2 for No): ")
                    if user_input3=="1":
                        break
                    elif user_input3=="2":
                        break_loop=True
                        break
                    else:
                        print("Invalid Input Try Again!")
            if break_loop==True:
                break  
            Asset.remove_already_booked(temp_assets, user_asset_choice)

        if not booked_assets:
            print("No assets selected. Reservation Failed!")
            return

        # Input start time
        while True:
            start_str = input("Enter reservation start (YYYY-MM-DD HH:MM:SS): ")
            try:
                start_dt = datetime.strptime(start_str, "%Y-%m-%d %H:%M:%S")
                if start_dt < current_datetime:
                    print("Start time cannot be in the past.")
                    continue
                break
            except ValueError:
                print("Invalid format.")

        # Input end time
        while True:
            end_str = input("Enter reservation end (YYYY-MM-DD HH:MM:SS): ")
            try:
                end_dt = datetime.strptime(end_str, "%Y-%m-%d %H:%M:%S")
                if end_dt <= start_dt:
                    print("End time must be after start time.")
                    continue
                break
            except ValueError:
                print("Invalid format! Please enter a date after the start datetime you entered!")
            
        if not Asset.asset_reservation_date_checker(booked_assets, start_dt):
            print("One or more assets already booked at that time. Reservation Failed!")
            return    

        # Create reservation object
        new_reservation = Reservation(user.get_username(), start_dt, end_dt)
        new_reservation.set_booked_assets(booked_assets)
        new_reservation.consumable_quantities = consumable_quantities
        reservations.append(new_reservation)

        # Update asset status and quantities
        Asset.change_status_and_end_datetimes(assets,booked_assets, end_dt, consumable_quantities)

        print("Reservation successful!")
        new_reservation.print_reservation()

        # Log reservation
        log.record_reservation_log(user, new_reservation)
    # --------------------------
    # Cancel reservation
    # --------------------------
    @staticmethod
    def cancel_reservation(user, reservations, assets):
        log = Log()
        user_role = user.get_role()

        # --------------------------
        # Admin can cancel any reservation
        # --------------------------
        if user_role == "Lab Asset Manager":
            for idx, res in enumerate(reservations):
                print(
                    f"{idx}: {res.get_reservation_maker()} | "
                    f"{res.get_time_start()} - {res.get_time_end()}"
                )

            try:
                choice = int(input("Enter reservation number to cancel: "))
                res_to_cancel = reservations.pop(choice)
                print("Reservation cancelled successfully.")

                # Restore quantities (LIST BASED FIX)
                for i, booked_asset in enumerate(res_to_cancel.booked_assets):
                    qty = res_to_cancel.consumable_quantities[i]

                    # Find the real asset object in the master list
                    for real in assets:
                        if real.get_asset_name() == booked_asset.get_asset_name():
                            real.restore_quantity(qty)
                            real.remove_reservation_end(res_to_cancel.get_time_end())
                            break

                log.record_cancellation_log(user, res_to_cancel)

            except (ValueError, IndexError):
                print("Invalid selection.")
            return

        # --------------------------
        # Normal users cancel their own reservations only
        # --------------------------
        user_res = [
            (idx, r)
            for idx, r in enumerate(reservations)
            if r.get_reservation_maker() == user.get_username()
        ]

        if not user_res:
            print("You have no reservations to cancel.")
            return

        print("Your Reservations:")
        for idx, (real_idx, r) in enumerate(user_res):
            print(f"{idx}: {r.get_time_start()} - {r.get_time_end()}")

        try:
            selection = int(input("Enter reservation number to cancel: "))
            real_index = user_res[selection][0]
            res_to_cancel = reservations.pop(real_index)
            print("Reservation cancelled successfully.")

        
            for i, booked_asset in enumerate(res_to_cancel.booked_assets):
                qty = res_to_cancel.consumable_quantities[i]

                for real in assets:
                    if real.get_asset_name() == booked_asset.get_asset_name():
                        real.restore_quantity(qty)
                        real.remove_reservation_end(res_to_cancel.get_time_end())
                        break

            log.record_cancellation_log(user, res_to_cancel)

        except (ValueError, IndexError):
            print("Invalid selection.")

    # List all reservations (admin)
    # --------------------------
    @staticmethod
    def list_all_reservations(user, reservations):
        if user.get_role() != "Lab Asset Manager":
            print("You are not the Lab Administrator! Please choose another option.")
            return

        print("Here is a list of all Reservations")
        reservation_number = 1
        for r in reservations:
            print(f"Reservation {reservation_number}:")
            r.print_reservation()
            print("------------------------------------------")
            reservation_number += 1

    # --------------------------
    # Remove Expired
    # --------------------------
    @staticmethod
    def remove_expired_reservations(assets, reservations):
        """Checks for reservations that have ended and removes them from the active list."""
        now = datetime.now()
        # Iterate backwards to safely remove items from list while iterating
        for i in range(len(reservations) - 1, -1, -1):
            res = reservations[i]
            # If the end time has passed
            if res.get_time_end() < now:
                # We need to tell the assets involved that this time block is free
                    for b in assets:
                        for asset in res.booked_assets:
                            if asset.get_asset_name()==b.get_asset_name():
                                if b.get_type() != "Consumable":
                                    b.restore_quantity(asset.get_quantity())
                                    b.self
                                    time_str = res.get_time_end().strftime("%Y-%m-%d %H:%M:%S")
                                    b.remove_reservation_end(time_str)
                    # Remove from the local runtime list
                    reservations.pop(i)

    # --------------------------
    # Reservation menu
    # --------------------------
    @staticmethod
    def print_reservation_menu():
        print("Would you like to:")
        print("1. Book a reservation")
        print("2. Cancel a reservation")
        print("3. See all your current reservations")
        print("4. See all current reservations (Admin only)")
        print("5. Return to main menu")
        print("6. Exit the application")

        user_choice = input("Please enter your choice: ").strip()
        try:
            return int(user_choice)
        except ValueError:
            return -1

    @staticmethod
    def reservation_menu(current_user, assets, reservations):
        print("Welcome to the Reservation Menu!")

        # Clean up expired reservations here
        Reservation.remove_expired_reservations(assets, reservations)

        user_choice = 0
        while user_choice != 6:
            user_choice = Reservation.print_reservation_menu()
            if user_choice == 1:
                Reservation.make_reservation(current_user, assets, reservations)
            elif user_choice == 2:
                Reservation.cancel_reservation(current_user, reservations,assets)
            elif user_choice == 3:
                Reservation.list_user_reservations(current_user, reservations)
            elif user_choice == 4:
                Reservation.list_all_reservations(current_user, reservations)
            elif user_choice == 5:
                print("Returning to main menu...")
                return
            elif user_choice == 6:
                sys.exit("Exiting Application. Goodbye!")
            else:
                print("Invalid choice. Try again.")
    @staticmethod
    def load_reservations_from_logs(all_assets):
        """
        Parse the usage_logs.json and return a list of active Reservation objects.
        Handles consumables as either a dict (old logs) or a list (new logs).
        """
        log = Log()
        logs = log.load_logs()
        reservations = []

        for entry in logs:
            if entry.get("log_type") != "Reservation":
                continue

            # Skip cancelled reservations
            cancelled = any(
                cancel.get("log_type") == "Cancellation"
                and cancel.get("canceled_reservation_owner") == entry.get("reservation_owner")
                and cancel.get("start_time") == entry.get("start_time")
                and cancel.get("end_time") == entry.get("end_time")
                for cancel in logs
            )
            if cancelled:
                continue

            start_dt = datetime.strptime(entry.get("start_time"), "%Y-%m-%d %H:%M:%S")
            end_dt = datetime.strptime(entry.get("end_time"), "%Y-%m-%d %H:%M:%S")

            res = Reservation(entry.get("reservation_owner"), start_dt, end_dt)

            # Resolve booked assets
            asset_names = entry.get("assets", [])
            booked_assets = []
            for name in asset_names:
                found = Asset.get_booked_asset(all_assets, name)
                if found:
                    booked_assets.append(found)
            res.booked_assets = booked_assets

            # Resolve consumable quantities
            consumables = entry.get("consumables", {})
            quantities_list = []

            if isinstance(consumables, dict):
                # Old format: dict of asset_name -> quantity
                for asset in booked_assets:
                    qty = consumables.get(asset.get_asset_name(), 0)
                    quantities_list.append(qty)
            elif isinstance(consumables, list):
                # New format: list aligned with booked_assets
                quantities_list = consumables[:len(booked_assets)]  # ensure no out-of-range
            else:
                # Fallback: zero quantities
                quantities_list = [0] * len(booked_assets)

            res.consumable_quantities = quantities_list

            reservations.append(res)

        return reservations
