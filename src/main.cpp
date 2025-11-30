#include <iostream>
#include <string>
#include <chrono>
#include <thread>
#include <map>
#include <vector>
#include <ctime>





#include "Log.h"
#include "Asset.h"
#include "User.h"
#include "Reservation.h"

using namespace std;

int search_assets(string asset_id){
    for (auto& a : assets) {
        if (a.get_asset_id() == id) {
            return 1;
        }

        else{
            std::cout<<""
        }
    }
}

void set_threshold(std::vector<Asset>& assets) {
    std::string id;
    int threshold;

    std::cout << "Enter Asset ID to set threshold: ";
    std::cin >> id;

    std::cout << "Enter threshold value: ";
    std::cin >> threshold;

    for (auto& a : assets) {
        if (a.get_asset_id() == id) {
            a.change_threshold(threshold);
            std::cout << "Threshold for asset " << id << " set to " << threshold << ".\n";
            return;
        }
    }

}   
void add_asset(std::vector<Asset>& assets){

    
    std::string id, name, status, location, type,quantity;
    int quantity_num;

    
    std::cout << "Enter Asset ID: ";
    std::cin >> id;

    std::cout << "Enter Asset Name: ";
    std::cin >> name;

    std::cout << "Enter Status: ";
    std::cin >> status;

    std::cout << "Enter Asset Location: ";
    std::cin >> location;

    std::cout << "Enter Asset Type: ";
    std::cin >> type;

    std::cout << "Enter quantity: ";
    std::cin >> quantity;

    quantity_num = std::stoi(quantity);


      
      
        Asset newAsset(id, name, status, location, type, quantity_num);

    
        assets.push_back(newAsset);

        std::cout << "Asset added successfully!\n";

}

void Book_Reservations(User& currentUser, std::vector<Asset>& assets, std::map<string,Reservation>& reservations){
    string user_input
    std::cout<<"Would you like to book a reservation(enter 'Yes' or 'No'):"<<std::endl;
    std::cin<<user_input;
    do{
        std::cout<<"Incorrect input!"<<std::endl;
        std::cout<<"Would you like to book a reservation(enter 'Yes' or 'No'):"<<std::endl;
        std::cin<<user_input;
        if(user_input=="Yes"){
            string id;
            do{
                std::cout<<"Please enter the id of the asset you would like to book: "<<std::endl;
                std::cin>>id;


            }while()
        }

    }while(user_input!="Yes" or user_input!="No")
    


    
}

void Cancel_Reservation(User& currentUser, std::vector<Asset>& assetDatabase, std::map<string,Reservation>& reservationDatabase){

}


void list_assets(User& user, string currentUserRole,std::vector<Asset>& assets, std::map<string,Reservation>& reservations){   
 
    if (assets.empty()) {
        std::cout << "\nNo assets in inventory.\n";
        return;
    }

    std::cout << "\n--- Asset Inventory ---\n";
    for (auto& a : assets) {
        std::cout << "ID:       " << a.get_asset_id()   << "\n"
                  << "Name:     " << a.get_asset_name()      << "\n"
                  << "Status:   " << a.get_status()    << "\n"
                  << "Location: " << a.get_location()  << "\n"
                  << "Type:     " << a.get_type()      << "\n"
                  << "Quantity: " << a.get_quantity() << "\n"
                  << "Threshold: " << a.get_threshold() << "\n";
                  
        if (a.is_low_stock()) {
            std::cout << "Status: LOW STOCK\n";
        }
               std::cout << "-----------------------------\n";
    }
    


}

void Asset::update_status(std::string new_status) {
    asset_status = new_status;
}

void update_status(std::vector<Asset>& assets){
    std::string id;
    std::string new_status;

    std::cout << "Enter Asset ID to update: ";
    std::cin >> id;

    std::cout << "Enter new status: ";
    std::cin >> new_status;
  
    for (auto& a : assets) {
        if (a.get_asset_id() == id) {
            a.update_status(new_status);
            std::cout << "Status for " << id << " updated to '" << new_status << "'.\n";
           
        }
    }
}

//added functions for booking and canceling reservations to prevent main from getting cluttered
void filter_assets(User& user, string currentUserRole,std::vector<Asset>& assets, std::map<string,Reservation>& reservations){

}

int print_menu(User& user, string currentUserRole,std::vector<Asset>& assets, std::map<string,Reservation>& reservations){

    int user_choice; 

 std::cout << "\n--- Inventory Menu ---\n"
              << "1. Add Asset\n"
              << "2. List Assets\n"
              << "3. Update Status\n"
              << "4. Set threshold\n"
              << "5.Search/Filter Assets"
              << "6. Exit\n"           
              << "Enter your choice: ";

    std::cin >> user_choice;
    return user_choice;
}

int inventory_menu(User& user, string currentUserRole,std::vector<Asset>& assets, std::map<string,Reservation>& reservations){

    std::cout<<"Welcome to inventory";
    int user_choice;
    user_choice = print_menu();
    if(currentUserRole!="Lab Asset Manager"){
        if(user_choice==2){
            list_assets(assets)
        }
        if(user_choice==5){
            filter_assets(user, currentUserRole,assets, reservations)
        }
        while(user_choice!=2 || choice != 5){
            std::cout<<"You do not have permission to access these options!"
            <<"Please choose option 2 or 5"<<std::endl;
            if(user_choice==2){
                list_assets(assets)
            }
            if(user_choice==5){
                filter_assets()
            }
        }
    } 
 
    else{
        while(user_choice != 6){
        user_choice = print_menu(); 

            if(user_choice == 1){
                add_asset(assets);

            }
            if(user_choice == 2){
                list_assets(assets);

            }
            if(user_choice == 3){
                update_status(assets);

            }
            if(user_choice == 4){
                set_threshold(assets);
            }
            if(user_choice == 5){
                filter_assets()
            }
        }
    }
}

void MainMenu(User& user, string currentUserRole,std::vector<Asset>& assets, std::map<string,Reservation>& reservations){
    string choice;
    bool choice_is_correct;
    choice_is_correct=false;
    do{
        std::cout<<"Welcome to the main menu. Please choose from the following:"<<std::endl;
        std::cout<<"Option 1. Inventory Menu"<<std::endl;
        std::cout<<"Please choose 1(Enter the '1'):"<<std::endl;
        std::cin>>choice;
        if(choice==1){
            choice_is_correct=true;
            inventory_menu(user, currentUserRole, assets, reservations)
        }
    }while(choice_is_correct)



}


int main() {
    time_t currentTime;
    time(&currentTime);
    char* timeString = ctime(&currentTime); 
    std::cout << "Current date and time: " << timeString << std::endl;
    std::cout << "Welcome to the University Asset Management System!\n"
              << "Brought to you by SEG\n"
              << "--------------------------------------------------\n" << std::endl;

    // TEMP START
    // this map will hold our User objects, accessible by their username string.
    // temp due to importing json would be difficult
    std::map<string, User> userDatabase;
    
    
    //this is a reservation database and asset database for accessing assets and reservations.
    std::vector<Asset> assets;
    std::map<string,Reservation> reservations;
     //Adding four assets to assets database for testing
    Asset A001("A001", "Electron Microscope", "Available", "Lab Room 204", "Equipment", 3);
    Asset A002("A002", "Quantum Simulation Server", "Available", "Online - Data Center", "Software", 1);
    Asset A003("A003", "3D Printer", "Available", "Engineering Lab 105", "Equipment", 2);
    Asset A004("A004", "Laser Alignment System", "Low Stock", "Optics Lab 302", "Equipment", 4);
    assetDatabase.push_back(A001);
    assetDatabase.push_back(A002);
    assetDatabase.push_back(A003);
    assetDatabase.push_back(A004);


    // create the users required for UAT-I-001
    User student("u-test-01", "r_student", "r.student@uni.edu", "Research Student");
    User manager("u-test-02", "lam_user", "lam.user@uni.edu", "Lab Asset Manager");

    //added asset faculty reseacher for the purpose of FR-11:
    User faculty("u-test-03", "f_reseacher", "f.researcher@uni.edu","Faculty Researcher");

    // add users to the database
    // we use .get_username() in case the constructor ever changes the name.
    userDatabase.insert(std::make_pair(student.get_username(), student));
    userDatabase.insert(std::make_pair(manager.get_username(), manager));
    userDatabase.insert(std::make_pair(faculty.get_username(),faculty));
    // TEMP END

    // Track failures and lockouts per username for FR-09
    std::map<string, int> failedAttempts;
    std::map<string, std::chrono::steady_clock::time_point> lockoutEndTimes;

    bool applicationRunning = true;

    while (applicationRunning) {
        string username = "";
        string password = "";

        cout << "\n=== SYSTEM LOGIN ===\n";
        cout << "Enter username (or type 'exit' to quit): ";
        cin >> username;

        if (username == "exit") {
            applicationRunning = false;
            continue;
        }

        // --- FR-09: CHECK LOCKOUT STATUS ---
        if (lockoutEndTimes.count(username)) {
            auto now = std::chrono::steady_clock::now();
            if (now < lockoutEndTimes[username]) {
                auto remaining = std::chrono::duration_cast<std::chrono::minutes>(lockoutEndTimes[username] - now).count();
                cout << "\n[ACCESS DENIED] This account is temporarily locked due to excessive failed attempts.\n";
                cout << "Please try again in " << remaining + 1 << " minutes.\n";
                continue; // Skip to next iteration of the main loop
            } else {
                // Lockout expired, reset counters
                lockoutEndTimes.erase(username);
                failedAttempts[username] = 0;
            }
        }

        cout << "Enter password: ";
        cin >> password;

        bool loginSuccess = false;
        string currentUserRole = "";

        // check if the username exists in our database
        if (userDatabase.count(username)) {
            // get a reference to the user object
            // .at() will throw an exception if not found, but .count() already checked.
            User& user = userDatabase.at(username);

            // call the user's login method (as defined in User.h)
            if (user.login(username, password)) {
                loginSuccess = true;
                // get the role from the user object
                currentUserRole = user.get_role();
            }
        }

        // --- ATTEMPT LOGIN ---
        if (loginSuccess) {
            // SUCCESSFUL LOGIN
            cout << "\nLogin successful! Welcome, " << username << "." << std::endl;

            // Reset failed attempts on success (FR-09 rolling window reset)
            failedAttempts[username] = 0;

            // --- FR-01: ROLE IDENTIFICATION ---
            cout << " identified as: [" << currentUserRole << "]\n" << std::endl;

            // TODO: Call your main menu function here, passing the currentUserRole
            // e.g., MainMenu(username, currentUserRole);
            MainMenu(user, currentUserRole,assets,reservations)


        } else {
            // FAILED LOGIN
            failedAttempts[username]++;
            int attempts = failedAttempts[username];

            cout << "\n[ERROR] Invalid username or password." << std::endl;
            cout << "Attempt " << attempts << " of 5." << std::endl;

            // --- FR-09: LOCKOUT LOGIC ---
            if (attempts >= 5) {
                cout << "\n[SECURITY ALERT] Too many failed attempts. Account locked for 10 minutes." << std::endl;

                // Set lockout time to 10 minutes from now
                lockoutEndTimes[username] = std::chrono::steady_clock::now() + std::chrono::minutes(10);

                // FR-09: Notify Lab Asset Manager (Stubbed)
                 cout << "[SYSTEM LOG] Notification sent to Lab Asset Manager: User '"
                      << username << "' locked out due to 5 failed login attempts.\n";

                 // Reset attempts so they don't immediately re-lock after 10 mins if they fail once more
                 failedAttempts[username] = 0;
            }
        }
    }

    cout << "Exiting application. Goodbye!" << std::endl;




    return 0;
}