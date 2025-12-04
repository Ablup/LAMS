# Import Libraries
import datetime


# Import Classes
from classes.User import User
from classes.Alert import Alert
from classes.Asset import Asset
from classes.Reservation import Reservation
from classes.Log import Log
from classes.Asset import parse_asset_JSON
from classes.Asset import inventory_menu

# -----[ Helper Functions] -----
# Login
def login(failed_attempts, lockout):

    while True:
        print("\n----- [SYSTEM LOGIN] -----")
        print("Type 'back' to Return to Main Menu")

        username = input("Enter Username: ").strip()

        if username.lower() == 'back':
            return None

        # ----- FR-09: Check Lockout Status -----
        if username in lockout:
            now = datetime.datetime.now()
            if now < lockout[username]:
                remaining = int((lockout[username] - now).total_seconds() // 60) + 1
                print(f"\n\033[31m[ACCESS DENIED] Account Locked. Try Again in {remaining} Minutes.\033[0m")
                continue
            else:
                # Lockout Expired
                del lockout[username]
                failed_attempts[username] = 0

        password = input("Enter Password: ").strip()

        # ----- Attempt Authentication -----
        authenticated_user = User.login_user(username, password)

        if authenticated_user:
            # SUCCESS
            print(f"\n\033[32mLogin Successful! Welcome, {authenticated_user.get_username()}.\033[0m")

            # Reset Counters on Success
            failed_attempts[username] = 0
            return authenticated_user
        else:
            # FAILURE
            current_fails = failed_attempts.get(username, 0) + 1
            failed_attempts[username] = current_fails

            print(f"\n\033[31m[ERROR] Invalid Username or Password.\033[0m")
            print(f"Attempt {current_fails} of 5.")

            # ----- FR-09: Apply Lockout -----
            if current_fails >= 5:
                print("\033[31m[SECURITY ALERT] Too Many Failed Attempts. Account Locked for 10 Minutes.\033[0m")
                lockout[username] = datetime.datetime.now() + datetime.timedelta(minutes=1)
                print(f"\033[34m[SYSTEM LOG] Notification Sent to Lab Manager: User '{username}' Locked Out.\033[0m")

                failed_attempts[username] = 0

# ----- [Main] -----
def main():
    failed_attempts = {}
    lockout = {}

    print(f"Current Date: {datetime.datetime.now().strftime('%c')}")
    print("Welcome to the Lab Asset Management System by SEG")

    while True:
        print("\n" + ("-" * 50))
        print("                    MAIN MENU                    ")
        print("-" * 50)
        print("1. Log In")
        print("2.Access Assets Menu")
        print("3. Access Reservations Menu")
        print("4.Display Logs")
        print("5. Exit Application")
        print("-" * 50)

        choice = input("Select an Option (1-2): ").strip()

        if choice == '1':
            current_user = login(failed_attempts, lockout)

            if current_user:
                role = current_user.get_role()
                print(f"Identified as: [{role}]")
                # --- Role Routing ---
                if role == "Research Student":
                    print("Welcome to the Student Menu")
                    choice=-1
                    while choice !=3:
                        print("1.Access Assets Menu")
                        print("2. Access Reservations Menu")
                        print("3.Exit Application")
                        choice=input("Choose an Option: ")
                        if choice=="1":
                            assets=Asset.parse_asset_JSON()
                            inventory_menu(assets,current_user.get_role())
                        elif choice=="2":
                            assets=Asset.parse_asset_JSON()
                            reservations=Reservation.load_reservations_from_logs(assets)
                            Reservation.reservation_menu(current_user,assets,reservations)
                        elif choice=="3":
                            print("Exiting Application. Goodbye!")
                            return
                        else:
                            print("Invalid Option!")
                elif role == "Lab Asset Manager":
                    print("Welcome to the Lab Asset Manager Menu")
                    while choice !=4:
                        print("1.Access Assets Menu")
                        print("2. Access Reservations Menu")
                        print("3.Access Logs Menu")
                        print("4.Exit Application")
                        choice=input("Choose an Option: ")
                        if choice=="1":
                            assets = parse_asset_JSON()
                            inventory_menu(assets,current_user.get_role())
                        elif choice=="2":
                            assets = parse_asset_JSON()
                            reservations=Reservation.load_reservations_from_logs(assets)
                            Reservation.reservation_menu(current_user,assets,reservations)
                        elif choice=="3": 
                            log = Log()
                            log.print_logs()
                        elif choice=="4":
                            print("Exiting Application. Goodbye!")
                            return
                        else:
                            print("Invalid Option!")
                    
                elif role == "Faculty Researcher":
                    print("Welcome to the Faculty Researcher")
                    choice=-1
                    while choice !=3:
                        print("1.Access Assets Menu")
                        print("2. Access Reservations Menu")
                        print("3.Exit Application")
                        choice=input("Choose an Option: ")
                        if choice=="1":
                            assets=Asset.parse_asset_JSON()
                            inventory_menu(assets,current_user.get_role())
                        elif choice=="2":
                            assets=Asset.parse_asset_JSON()
                            reservations=Reservation.load_reservations_from_logs(assets)
                            Reservation.reservation_menu(current_user,assets,reservations)
                        elif choice=="3":
                            print("Exiting Application. Goodbye!")
                            return
                        else:
                            print("Invalid Option!")
                    
                else:
                    print(">> Unknown Role. Contact Administrator.")

                print("\nLogging Out...")
        elif choice == '2':
            print("Exiting Application. Goodbye!")
            break

        

        else:
            print("\033[31mInvalid Selection. Please Enter 1 or 2.\033[0m")

if __name__ == "__main__":
    main()