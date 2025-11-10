/*

    Author: Noah Gregie
    Declartion of the asset class
    date: 10/28/25
    Supported User Stories:
    E4-UR-01
    E4-UR-02
    E4-UR-03

*/


#ifndef ASSET_H
#define ASSET_H

#include <string>
#include <vector>
class Asset{

private:

    std::string asset_id; // uniquie idenifier 
    std::string asset_name; // name of asset
    std::string asset_status; // curret asset state
    std::string asset_type; // Category of asset 
    std::string asset_location; //physical or online location of asset
    int asset_quantity;
    int asset_threshold;

public:
    // constructor 
    Asset(std::string id, std::string name,std::string status, std::string location, std::string type, int quantity);


    //methods

    /*
        Adds a asset to the system.
        Parms: Location of the asset
    */
    void add_asset(std::vector<Asset>& assets);


    /*
        prints out the menu to slected what to do 
    
    */
    void change_threshold(int threshold);
    void list_assets(std::vector<Asset>& assets);

    int print_menu();

    
   void set_threshold(std::vector<Asset>& assets);

  
    bool is_low_stock() const;


    /*
        upadate the current status of the asset
        parms: The updated status string
    */
    void update_asset_status(std::vector<Asset>& assets);

    void update_status(std::string new_status);
    /*
        Checks whether the asset is available for use 
        Returns true if the status is available and false otherwise
    */
    bool get_availability()const;
    /*
        Logs a maintence event when a asset is updated
        param: the date the maintence was preformed
    */
    void logMaintenance(std::string date); 
    

    //Getters

    
    std::string get_asset_id() const;
    std::string get_asset_name() const;
    std::string get_status() const;
    std::string get_location() const;
    std::string get_type()const;
    int get_quantity()const;
    int get_threshold() const;

    

};











#endif