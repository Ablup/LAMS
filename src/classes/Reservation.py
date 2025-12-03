# Author: Samuel Dressel
# Purpose: Handles creation, cancellation, and management of reservations,
#          fully integrated with logging system and asset updates.

import src.main as main
import sys
from datetime import datetime
from src.Log import Log  # Assuming Log class is in src/Log.py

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
        self.consumable_quantities = {}  # track consumable quantities per asset

    # Getters
    def get_reservation_maker(self):
        return self.reservation_maker

    def get_time_start(self):
        return self.time_start

    def get_time_end(self):
        return self.time_end

    # Setters
    def set_reservation_maker(self, user):
        self.reservation_maker = user

    def set_time_start(self, time_start):
        self.time_start = time_start

    def set_time_end(self, time_end):
        self.time_end = time_end

    def set_booked_assets(self, assets):
        self.booked_assets = assets

    # Print reservation details
    def print_reservation(self):
        print(f"Reservation Owner: {self.reservation_maker}")
        print(f"Reservation Start: {self.time_start}")
        print(f"Reservation End: {self.time_end}")
        if self.booked_assets:
            print("Booked Assets:")
            main.Asset.list_assets(self.booked_assets)
        else:
            print("No assets booked.")

    # --- Core Methods ---
    @staticmethod
    def make_reservation(user, assets, reservations):
        log = Log()
        current_datetime = datetime.now()
        temp_assets = assets.copy()
        booked_assets = []
        consumable_quantities = {}

        main.Asset.list_assets_for_reservation(assets)

        while True:
            main.Asset.remove_unreservable_assets(temp_assets)
            user_asset_choice = input("Enter Name of Asset to be Booked (or press Enter to finish): ").strip()
            if user_asset_choice == "":
                break

            if not main.Asset.does_asset_exist(temp_assets, user_asset_choice):
                print("Asset doesn't exist or already booked.")
                continue

            asset = main.Asset.get_booked_asset(assets, user_asset_choice)

            if asset.get_type() == "Consumable":
                while True:
                    try:
                        quantity = int(input(f"Enter quantity for {user_asset_choice} (1-{asset.get_quantity()}): "))
                        if 1 <= quantity <= asset.get_quantity():
                            break
                        else:
                            print("Invalid quantity.")
                    except ValueError:
                        print("Enter a valid number.")
                consumable_quantities[asset.get_asset_name()] = quantity

            booked_assets.append(asset)
            main.Asset.remove_already_booked(temp_assets, user_asset_choice)

        if not booked_assets:
            print("No assets selected. Reservation cancelled.")
            return

        # Input start and end times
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

        while True:
            end_str = input("Enter reservation end (YYYY-MM-DD HH:MM:SS): ")
            try:
                end_dt = datetime.strptime(end_str, "%Y-%m-%d %H:%M:%S")
                if end_dt < start_dt:
                    print("End time must be after start time.")
                    continue
                break
            except ValueError:
                print("Invalid format.")

        if not main.Asset.asset_reservation_date_checker(booked_assets, start_dt):
            print("One or more assets already booked at that time.")
            return

        # Create reservation object
        new_reservation = Reservation(user.get_username(), start_dt, end_dt)
        new_reservation.set_booked_assets(booked_assets)
        new_reservation.consumable_quantities = consumable_quantities
        reservations.append(new_reservation)

        # Update asset statuses and quantities
        main.Asset.change_status_and_end_datetimes(booked_assets, end_dt, list(consumable_quantities.values()))

        print("Reservation successful!")
        new_reservation.print_reservation()

        # Log reservation
        log.record_reservation_log(user, new_reservation)

    @staticmethod
    def cancel_reservation(user, reservations):
        log = Log()
        user_role = user.get_role()
        user_res_list = []

        # Lab Asset Manager can cancel any reservation
        if user_role == "Lab Asset Manager":
            for idx, res in enumerate(reservations):
                print(f"{idx}: {res.get_reservation_maker()} | {res.get_time_start()} - {res.get_time_end()}")
            try:
                choice = int(input("Enter reservation number to cancel: "))
                res_to_cancel = reservations.pop(choice)
                print("Reservation cancelled successfully.")

                # Restore assets
                for asset in res_to_cancel.booked_assets:
                    if asset.get_type() == "Consumable":
                        quantity = res_to_cancel.consumable_quantities.get(asset.get_asset_name(), 0)
                        asset.restore_quantity(quantity)
                    else:
                        asset.remove_reservation_end(res_to_cancel.get_time_end())

                # Log cancellation
                log.record_reservation_log(user, res_to_cancel)
            except (ValueError, IndexError):
                print("Invalid selection.")
            return

        # Regular users can cancel only their future reservations
        for res in reservations:
            if res.get_reservation_maker() == user.get_username() and res.get_time_start() > datetime.now():
                user_res_list.append(res)

        if not user_res_list:
            print("No cancellable reservations found.")
            return

        for idx, res in enumerate(user_res_list):
            print(f"{idx}: {res.get_time_start()} - {res.get_time_end()}")
        try:
            choice = int(input("Enter reservation number to cancel: "))
            res_to_cancel = user_res_list[choice]
            reservations.remove(res_to_cancel)
            print("Reservation cancelled successfully.")

            for asset in res_to_cancel.booked_assets:
                if asset.get_type() == "Consumable":
                    quantity = res_to_cancel.consumable_quantities.get(asset.get_asset_name(), 0)
                    asset.restore_quantity(quantity)
                else:
                    asset.remove_reservation_end(res_to_cancel.get_time_end())

            # Log cancellation
            log.record_reservation_log(user, res_to_cancel)

        except (ValueError, IndexError):
            print("Invalid selection.")

    @staticmethod
    def list_user_reservations(user, reservations):
        found = False
        for idx, res in enumerate(reservations):
            if res.get_reservation_maker() == user.get_username():
                print(f"{idx}: {res.get_time_start()} - {res.get_time_end()}")
                found = True
        if not found:
            print("No reservations found.")

    @staticmethod
    def list_all_reservations(user, reservations):
        if user.get_role() != "Lab Asset Manager":
            print("Only Lab Asset Manager can view all reservations.")
            return
        for idx, res in enumerate(reservations):
            print(f"{idx}: {res.get_reservation_maker()} | {res.get_time_start()} - {res.get_time_end()}")

    @staticmethod
    def reservation_menu(current_user, assets, reservations):
        while True:
            print("\n--- Reservation Menu ---")
            print("1. Book a reservation")
            print("2. Cancel a reservation")
            print("3. List your reservations")
            print("4. List all reservations (Lab Asset Manager)")
            print("5. Exit menu")
            choice = input("Enter your choice: ")

            if choice == "1":
                Reservation.make_reservation(current_user, assets, reservations)
            elif choice == "2":
                Reservation.cancel_reservation(current_user, reservations)
            elif choice == "3":
                Reservation.list_user_reservations(current_user, reservations)
            elif choice == "4":
                Reservation.list_all_reservations(current_user, reservations)
            elif choice == "5":
                break
            else:
                print("Invalid choice. Try again.")