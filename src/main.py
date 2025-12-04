# Import Libraries
import datetime
import sys  # Added for clean exit

# Import Classes
# Ensure these files exist in your classes/ folder
from classes.Asset import inventory_menu, parse_asset_JSON
from classes.Log import Log
from classes.Reservation import Reservation
from classes.User import User

# -----[ Helper Functions] -----


def login(failed_attempts, lockout):
    """
    Handles User Authentication with Lockout Logic (FR-01, FR-09)
    """
    while True:
        print("\n----- [SYSTEM LOGIN] -----")
        print("Type 'back' to Return to Main Menu")

        username = input("Enter Username: ").strip()

        if username.lower() == "back":
            return None

        # ----- FR-09: Check Lockout Status -----
        if username in lockout:
            password = input("Enter Password: ").strip()
            now = datetime.datetime.now()
            if now < lockout[username]:
                remaining = int((lockout[username] - now).total_seconds() // 60) + 1
                print(
                    f"\n\033[31m[ACCESS DENIED] Account Locked. Try Again in {remaining} Minutes.\033[0m"
                )
                continue
            else:
                del lockout[username]
                failed_attempts[username] = 0

        password = input("Enter Password: ").strip()

        # ----- Attempt Authentication -----
        authenticated_user = User.login_user(username, password)

        if authenticated_user:
            print(
                f"\n\033[32mLogin Successful! Welcome, {authenticated_user.get_username()}.\033[0m"
            )
            failed_attempts[username] = 0
            return authenticated_user
        else:
            current_fails = failed_attempts.get(username, 0) + 1
            failed_attempts[username] = current_fails
            print(f"\n\033[31m[ERROR] Invalid Username or Password.\033[0m")
            print(f"Attempt {current_fails} of 5.")

            if current_fails >= 5:
                print(
                    "\033[31m[SECURITY ALERT] Too Many Failed Attempts. Account Locked for 10 Minutes.\033[0m"
                )
                lockout[username] = datetime.datetime.now() + datetime.timedelta(
                    minutes=10
                )
                print(
                    f"\033[34m[SYSTEM LOG] Notification Sent to Lab Manager: User '{username}' Locked Out.\033[0m"
                )
                failed_attempts[username] = 0


# ----- [Main Application Loop] -----
def main():
    failed_attempts = {}
    lockout = {}

    print(f"Current Date: {datetime.datetime.now().strftime('%c')}")
    print("Welcome to the Lab Asset Management System by SEG (Intermediate Version)")

    while True:
        print("\n=== Main Menu ===")
        print("1. Login")
        print("2. Exit")

        choice = input("Select an Option (1-2): ").strip()

        if choice == "1":
            current_user = login(failed_attempts, lockout)

            if current_user:
                role = current_user.get_role()
                print(f"Identified as: [{role}]")

                user_choice = -1
                while user_choice != "4":
                    print(f"\n--- {role} Menu ---")
                    print("1. Access Assets Inventory")
                    print("2. Access Reservations")

                    # --- PERMISSION CHECK 1: Only show this option to Managers ---
                    if role == "Lab Asset Manager":
                        print("3. Access Logs")

                    print("4. Logout")

                    user_choice = input("Choose an Option: ").strip()

                    # --- Option 1: Inventory ---
                    if user_choice == "1":
                        assets = parse_asset_JSON()
                        inventory_menu(assets, role)

                    # --- Option 2: Reservations ---
                    elif user_choice == "2":
                        assets = parse_asset_JSON()
                        reservations = Reservation.load_reservations_from_logs(assets)
                        Reservation.reservation_menu(current_user, assets, reservations)

                    # --- Option 3: Logs (RESTRICTED) ---
                    elif user_choice == "3":
                        # --- PERMISSION CHECK 2: Block access if not Manager ---
                        if role == "Lab Asset Manager":
                            logger = Log()
                            logger.print_logs()
                        else:
                            print(
                                "\033[31m[PERMISSION DENIED] Only Lab Asset Managers can view system logs.\033[0m"
                            )

                    # --- Option 4: Logout ---
                    elif user_choice == "4":
                        print("Logging Out...")
                        break

                    else:
                        print("Invalid Option!")

        elif choice == "2":
            print("Exiting System. Goodbye!")
            sys.exit()

        else:
            print("Invalid selection. Please try again.")


if __name__ == "__main__":
    main()
