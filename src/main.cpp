#include <iostream> // For input/output operations like std::cout, std::cin
#include <chrono>
#include <string>

#include "Log.h"
#include "Asset.h"
#include "User.h"

using namespace std;

int main() {
    // Your code goes here
    std::cout << "Welcome to the Asset Management System!"  << std::endl;

    //Login Loop Start
    string username = "user123";
    string password = "password123";

    //Loop login functionality
    do {
        //Get User Input
        cout << "Enter username: ";
        cin >> username;
        cout << "Enter password: ";
        cin >> password;

    } while (Login(username, password));

    return 0; // Indicates successful program execution
}
