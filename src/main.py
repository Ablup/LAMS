# import libraries
import datetime
import time

# class imports
from classes.User import User

# ----- [Login] -----
def login():
    # State Tracking for FR-09
    failed_attempts = {}
    lockout_end_times = {}

    while True:
        print("\n----- [SYSTEM LOGIN] -----")

        username = input("Enter Username: ").strip()

        if username.lower() == 'exit':
            return None

        # ----- FR-09: Check Lockout Status -----
        if username in lockout_end_times:
            now = datetime.datetime.now()
            if now < lockout_end_times[username]:
                # Calculate Remaining Minutes
                remaining = int((lockout_end_times[username] - now).total_seconds() // 60) + 1
                print(f"\n\033[31m[ACCESS DENIED] Account Locked Due to Excessive Failures.\033[0m")
                print(f"Please Try Again in {remaining} Minutes.")
                continue # Skip to Next Loop Iteration
            else:
                # Lockout Expired, Clean up
                del lockout_end_times[username]
                failed_attempts[username] = 0

        password = input("Enter Password: ").strip()

        # ----- Attempt Authentication -----
        # Use the User Class to Check the JSON file
        authenticated_user = User.login_user(username, password)

        if authenticated_user:
            # SUCCESS
            print(f"\n\033[32mLogin Successful! Welcome, {authenticated_user.get_username()}.\033[0m")
            print(f"Identified as: [{authenticated_user.get_role()}]")

            # Reset counters
            failed_attempts[username] = 0
            return authenticated_user
        else:
            # FAILURE
            # Initialize or Increment Failure Count
            current_fails = failed_attempts.get(username, 0) + 1
            failed_attempts[username] = current_fails

            print(f"\n\033[31m[ERROR] Invalid Username or Password.\033[0m")
            print(f"Attempt {current_fails} of 5.")

            # ----- FR-09: Apply Lockout -----
            if current_fails >= 5:
                print("\033[31m[SECURITY ALERT] Too Many Failed Attempts. Account Locked for 10 Minutes.\033[0m")

                # Set Lock Expiry (Now + 10 mins)
                lockout_end_times[username] = datetime.datetime.now() + datetime.timedelta(minutes=10)

                # FR-09 Notification
                print(f"\033[34m[SYSTEM LOG] Notification Sent to Lab Manager: User '{username}' Locked Out.\033[0m")

                # Reset Attempts so Logic Holds Cleanly After Lock Expires
                failed_attempts[username] = 0

# ----- [Main] -----
def main():
    # Display Header
    print(f"Current Date: {datetime.datetime.now().strftime('%c')}")
    print("Welcome to the Lab Asset Management System by SEG")
    print("-" * 50)

    current_user = login()

    # User Typed 'exit'
    if current_user is None:
        print("Exiting Application. Goodbye!")
        return

    role = current_user.get_role()

    if role == "Research Student":
        print(">> Loading Student Menu...")

    elif role == "Lab Asset Manager":
        print(">> Loading Manager Dashboard...")

    elif role == "Faculty Researcher":
        print(">> Loading Faculty Dashboard...")

    else:
        print(">> Unknown Role. Contact Administrator.")

if __name__ == "__main__":
    main()