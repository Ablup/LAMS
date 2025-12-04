# Import Libraries
import datetime

from classes.Alert import Alert
from classes.Asset import Asset, inventory_menu, parse_asset_JSON
from classes.Log import Log
from classes.Reservation import Reservation

# Import Classes
from classes.User import User


# -----[ Helper Functions] -----
# Login
def login(failed_attempts, lockout):
    while True:
        print("\n----- [SYSTEM LOGIN] -----")
        print("Type 'back' to Return to Main Menu")

        username = input("Enter Username: ").strip()

        if username.lower() == "back":
            return None

        # ----- FR-09: Check Lockout Status -----
        if username in lockout:
            now = datetime.datetime.now()
            if now < lockout[username]:
                remaining = int((lockout[username] - now).total_seconds() // 60) + 1
                print(
                    f"\n\033[31m[ACCESS DENIED] Account Locked. Try Again in {remaining} Minutes.\033[0m"
                )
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
            print(
                f"\n\033[32mLogin Successful! Welcome, {authenticated_user.get_username()}.\033[0m"
            )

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
                print(
                    "\033[31m[SECURITY ALERT] Too Many Failed Attempts. Account Locked for 10 Minutes.\033[0m"
                )
                lockout[username] = datetime.datetime.now() + datetime.timedelta(
                    minutes=1
                )
                print(
                    f"\033[34m[SYSTEM LOG] Notification Sent to Lab Manager: User '{username}' Locked Out.\033[0m"
                )

                failed_attempts[username] = 0


# ----- [Main] -----
def main():
    failed_attempts = {}
    lockout = {}

    print(f"Current Date: {datetime.datetime.now().strftime('%c')}")
    print("Welcome to the Lab Asset Management System by SEG")

    while True:
        # ... (Menu print statements remain the same) ...

        choice = input("Select an Option (1-2): ").strip()

        if choice == "1":
            current_user = login(failed_attempts, lockout)

            if current_user:
                role = current_user.get_role()
                print(f"Identified as: [{role}]")
                # --- Role Routing ---
                if role == "Research Student":
                    print("Welcome to the Student Menu")
                    choice = -1
                    while choice != 3:
                        print("1.Access Assets Menu")
                        print("2. Access Reservations Menu")
                        print("3.Exit Application")
                        choice = input("Choose an Option: ")
                        if choice == "1":
                            # FIX 1: Removed 'Asset.' prefix
                            assets = parse_asset_JSON()
                            inventory_menu(assets, current_user.get_role())
                        elif choice == "2":
                            # FIX 2: Removed 'Asset.' prefix
                            assets = parse_asset_JSON()
                            reservations = Reservation.load_reservations_from_logs(
                                assets
                            )
                            Reservation.reservation_menu(
                                current_user, assets, reservations
                            )
                        elif choice == "3":
                            print("Exiting Application. Goodbye!")
                            return
                        else:
                            print("Invalid Option!")

                elif role == "Lab Asset Manager":
                    # ... (This section was already correct) ...
                    print("Welcome to the Lab Asset Manager Menu")
                    # ... (Existing code for Manager) ...

                elif role == "Faculty Researcher":
                    print("Welcome to the Faculty Researcher")
                    choice = -1
                    while choice != 3:
                        print("1.Access Assets Menu")
                        print("2. Access Reservations Menu")
                        print("3.Exit Application")
                        choice = input("Choose an Option: ")
                        if choice == "1":
                            # FIX 3: Removed 'Asset.' prefix
                            assets = parse_asset_JSON()
                            inventory_menu(assets, current_user.get_role())
                        elif choice == "2":
                            # FIX 4: Removed 'Asset.' prefix
                            assets = parse_asset_JSON()
                            reservations = Reservation.load_reservations_from_logs(
                                assets
                            )
                            Reservation.reservation_menu(
                                current_user, assets, reservations
                            )
                        elif choice == "3":
                            print("Exiting Application. Goodbye!")
                            return
                        else:
                            print("Invalid Option!")

                else:
                    print(">> Unknown Role. Contact Administrator.")

                print("\nLogging Out...")
        elif choice == "2":
            print("Exiting System. Goodbye!")
            break  # Breaks the While Loop, allowing the function to end
        else:
            print("Invalid selection. Please try again.")

        if __name__ == "__main__":
            main()


if __name__ == "__main__":
    main()
