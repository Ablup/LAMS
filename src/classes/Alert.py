# Author: Brendon Wong
# Editor: Ethan Short
# Purpose: Handles system-wide notifications for Authentication, Inventory, and Status changes.

import json
from datetime import datetime


class Alert:
    FILE = "alerts.json"

    @staticmethod
    def save_alerts(message, user=None):
        """Saves all alerts in a json file"""
        try:
            with open("alerts.json", "r") as file:
                alerts = json.load(file)

        except (FileNotFoundError, json.JSONDecodeError):
            alerts = []

        alerts.append({
            "timestamp": datetime.now().isoformat(),
            "user": user,
            "message": message
        })

        with open(Alert.FILE, "w") as file:
            json.dump(alerts, file, indent=4)

    @staticmethod
    def check_alerts():
        """Prints out all past alerts"""
        try:
            with open("alerts.json") as file:
                data = json.load(file)

            if not data:
                print("----------------------------------------")
                print("No Alerts")
                print("----------------------------------------")
                return

            for i, alert in enumerate(data, start=1):
                print("\n----------------------------------------")
                print(f"Alert ID: {i}")
                print(f"Timestamp: {alert.get("timestamp")}")
                print(f"User: {alert.get("user")}")
                print(f"Message: {alert.get("message")}")
                print("----------------------------------------")

        except (FileNotFoundError, json.JSONDecodeError):
                print("\n----------------------------------------")
                print("No Alerts")
                print("----------------------------------------")

    @staticmethod
    def permission_denied_alert(user):
        """Sends an alert if a user is trying to acces something they aren't allowed"""
        print("\033[33m\n=== ALERT ===\nPermission Denied\n=============\033[0m")
        Alert.save_alerts("Permission Denied", user)

    # --- Login Alerts (FR-09) ---
    @staticmethod
    def alert_failed_login_attempt(user):
        """Sends a failed login attempt if they input their credentials wrong"""
        print("\033[33m\n=== ALERT ===\nIncorrect username or password\n=============\033[0m")
        Alert.save_alerts("Incorrect username or password", user)
        
    @staticmethod
    def notify_asset_manager_of_lockout(user):
        """Notifies asset manager when a user is locked out of their account"""
        # In a real app, this might send an email. For now, it prints to console log.
        print(f"\033[34m\n=== ALERT TO ASSET MANAGER ===\n[SYSTEM LOG] User '{user}' has been locked out.\n==============================\033[0m")
        Alert.save_alerts(f"User '{user}' has been locked out.", "Lab Asset Manager")

    @staticmethod
    def send_account_lockout(min, user):
        """Sends an alert that the user is locked out for 10 min"""
        print(f"\033[33m\n=== ALERT ===\nAccount Locked. Try Again in {min} Minutes\n=============\033[0m")
        Alert.save_alerts(f"Account Locked. Try Again in {min} Minutes", user)
    
    @staticmethod
    def alert_success(user):
        """Sends a login successful for the user"""
        print(f"\n\033[33m\n=== ALERT ===\nLogin Successful! Welcome, {user}.\n=============\033[0m")
        Alert.save_alerts(f"Login Successful! Welcome, {user}.", user)
    
    # --- Low Stock Alert (FR-14) ---
    @staticmethod
    def send_low_alert(amt):
        """Sends a low stock alert"""
        # Using ANSI color code (33 is yellow) for visual distinction
        print(f"\033[31m\n=== WARNING ===\nLow Stock (Threshold: {amt})\n=============\033[0m")


    # --- Asset Status Alert (FR-13) ---
    @staticmethod
    def send_status_alert(status, reason=None, expected_return=None):
        """Sends status update alert for asset"""
        print(f"\033[33m\n=== ALERT ===\nStatus Updated.\nSystem status changed to: {status}\033[0m")
        if status == "Out of Service":
            print(f"\033[33mReason: {reason}\033[0m")
            print(f"\033[33mExpected return: {expected_return}\n=============\033[0m\n")
            Alert.save_alerts(f"Status Updated. System status changed to: {status}. Reason: {reason} Expected return: {expected_return}", "ALL")
        else:
            print("\033[33m=============\033[0m")
            Alert.save_alerts(f"Status Updated. System status changed to: {status}")
