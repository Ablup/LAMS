# Author: Abram Gallup
# Editor: Ethan Short
# Purpose: Class representing a log entry in the system. Will store data in usage_logs.json

import json
import os
from datetime import datetime
from pathlib import Path

# Robust path handling
DATA_FILE = Path(__file__).parent.parent / "data" / "logs.json"


class Log:
    LOG_FILE = DATA_FILE

    def __init__(self):
        self._ensure_log_file_exists()

    # Ensure file exists
    def _ensure_log_file_exists(self):
        # Create directory if it doesn't exist
        self.LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

        if not os.path.exists(self.LOG_FILE):
            with open(self.LOG_FILE, "w") as f:
                json.dump([], f)

    # Load logs
    def load_logs(self):
        try:
            with open(self.LOG_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    # Save logs
    def save_logs(self, logs):
        with open(self.LOG_FILE, "w") as f:
            json.dump(logs, f, indent=4)

    # --------------------------

    def record_reservation_log(self, user, reservation):
        logs = self.load_logs()
        new_log_id = len(logs) + 1

        # Extract asset names and statuses safely
        asset_names = [a.get_asset_name() for a in reservation.booked_assets]
        asset_statuses = [a.get_status() for a in reservation.booked_assets]

        # Create the log entry dictionary
        log_entry = {
            "log_id": new_log_id,
            "log_type": "Reservation",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "user_id": user.get_username(),
            "reservation_owner": reservation.get_reservation_maker(),
            "start_time": reservation.get_time_start().strftime("%Y-%m-%d %H:%M:%S"),
            "end_time": reservation.get_time_end().strftime("%Y-%m-%d %H:%M:%S"),
            "assets": asset_names,
            "status": asset_statuses,
            "consumables": reservation.consumable_quantities,
        }

        # Save to file
        logs.append(log_entry)
        self.save_logs(logs)
        print("\n[LOG RECORDED] Reservation saved to usage_logs.json")

    # RECORD USER LOCKOUT LOG
    def record_lockout_log(self, user):
        logs = self.load_logs()
        new_log_id = len(logs) + 1

        lockout_entry = {
            "log_id": new_log_id,
            "log_type": "Lockout",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "user_id": user.get_username(),
            "reservation_owner": None,
            "start_time": None,
            "end_time": None,
            "assets": None,
            "status": None,
            "consumables": None, 
        }

        logs.append(lockout_entry)
        self.save_logs(logs)
        print("\n[LOG RECORDED] User lockout saved to usage_logs.json")

    # RECORD CANCELLATION + REMOVE RESERVATION + ASK FOR REASON
    # --------------------------
    def record_cancellation_log(self, user, reservation):
        logs = self.load_logs()
        new_log_id = len(logs) + 1
        reservation_owner = reservation.get_reservation_maker()

        # Prompt user for cancellation reason
        print("\nPlease enter the reason for cancelling this reservation:")
        cancellation_reason = input("Reason: ").strip()

        # Convert times for matching
        start_str = reservation.get_time_start().strftime("%Y-%m-%d %H:%M:%S")
        end_str = reservation.get_time_end().strftime("%Y-%m-%d %H:%M:%S")

        # STEP 1 — Remove the matching reservation entry
        # This filters out the original reservation so we don't have duplicates
        logs = [
            entry
            for entry in logs
            if not (
                entry.get("log_type") == "Reservation"
                and entry.get("reservation_owner") == reservation_owner
                and entry.get("start_time") == start_str
                and entry.get("end_time") == end_str
            )
        ]

        # STEP 2 — Add new cancellation log
        cancel_entry = {
            "log_id": new_log_id,
            "log_type": "Cancellation",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "user_id": user.get_username(),
            "canceled_reservation_owner": reservation_owner,
            "start_time": start_str,
            "end_time": end_str,
            "assets": [asset.get_asset_name() for asset in reservation.booked_assets],
            "status": [asset.get_status() for asset in reservation.booked_assets],
            "consumables": reservation.consumable_quantities,
            "cancellation_reason": cancellation_reason,
        }

        logs.append(cancel_entry)
        self.save_logs(logs)

        print(
            "\n[LOG RECORDED] Reservation removed and cancellation stored in usage_logs.json"
        )

    # Pretty print logs
    def print_logs(self):
        logs = self.load_logs()
        print("\n----- USAGE LOGS -----")
        if not logs:
            print("No usage logs found.")
            return

        for entry in logs:
            print("\nLog ID:", entry["log_id"])
            print("Type:", entry.get("log_type", "Unknown"))
            print("Timestamp:", entry["timestamp"])
            print("User:", entry["user_id"])
            print("Start:", entry["start_time"])
            print("End:", entry["end_time"])
            print("Assets:", entry["assets"])
            print("Status:", entry["status"])
            print("Consumables:", entry["consumables"])
            print("-" * 40)

    def remove_expired_reservations(self):
        logs = self.load_logs()
        now = datetime.now()
    
        cleaned_logs = []
    
        for entry in logs:
            # Only check reservation entries
            if entry.get("log_type") == "Reservation":
                end_time_str = entry.get("end_time")
    
                try:
                    end_time = datetime.strptime(end_time_str, "%Y-%m-%d %H:%M:%S")
                except ValueError:
                    # If date is malformed, keep the entry instead of crashing
                    cleaned_logs.append(entry)
                    continue
    
                # Skip (delete) expired reservations
                if end_time <= now:
                    continue
    
            # Keep everything else (non-expired reservations, cancellations, etc)
            cleaned_logs.append(entry)
    
        # Save updated logs
        self.save_logs(cleaned_logs)
        print("[LOG UPDATED] Expired reservations removed from logs.json.")
        
