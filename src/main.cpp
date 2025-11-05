#include <iostream> // For input/output operations like std::cout, std::cin
#include <chrono>
#include <string>

#include "Log.h"
#include "Asset.h"
#include "User.h"

using namespace std;

int main() {
    // Your code goes here
    std::cout << "Hello World!" << std::endl;

    string username = "user123";
    string password = "password123";

    //Loop login functionality
    while(true) {
        //Get User Input
        cout << "Enter username: ";
        cin >> username;
        cout << "Enter password: ";
        cin >> password;

        //Call Login Function
        Login(username, password);
    }

    return 0; // Indicates successful program execution
}
