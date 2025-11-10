#include <string>
#include <iostream>
#include "Asset.h"
#include <vector>


 // constructor 

 Asset::Asset(std::string id, std::string name, std::string status, std::string location, std::string type, int quantity)
    : asset_id(id), asset_name(name), asset_status(status),  asset_type(type),asset_location(location), asset_quantity(quantity),asset_threshold(0){
    }

 
std::string Asset::get_asset_id() const {
    return asset_id;
}

std::string Asset::get_asset_name() const {
    return asset_name;
}

std::string Asset::get_status() const {
    return asset_status;
}

std::string Asset::get_location() const {
    return asset_location;
}

std::string Asset::get_type() const {
    return asset_type;
}
int Asset::get_quantity() const {
    return asset_quantity;
}

int Asset::get_threshold() const {
    return asset_threshold;
}

void Asset::change_threshold(int threshold) {
    asset_threshold = threshold;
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

int print_menu(){

    int user_choice; 

 std::cout << "\n--- Inventory Menu ---\n"
              << "1. Add Asset\n"
              << "2. List Assets\n"
              << "3. Update Status\n"
              << "4. Set threshold\n"
              << "5. Exit\n"
            
              << "Enter your choice: ";

    std::cin >> user_choice;

    return user_choice;

}


bool Asset::is_low_stock() const {
    return asset_quantity < asset_threshold;
}


void list_assets(std::vector<Asset>& assets){

    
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


int main(){

 std::vector<Asset> assets;

 std::cout<<"Welcome to inventory";
 int user_choice;
 while(user_choice != 5){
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


 }
  


 


}