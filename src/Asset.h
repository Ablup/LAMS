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

class Asset{

private:

    std::string assetID; // uniquie idenifier 
    std::string name; // name of asset
    std::string status; // curret asset state
    std::string type; // Category of asset 
    std::string location; //physical or online location of asset


public:
    // constructor 
    Asset(std::string id, std::string name, std::string location, std::string type);


    //methods

    /*
        Adds a asset to the system.
        Parms: Location of the asset
    */
    void addAsset(std::string name, std::string location);

    /*
        upadate the current status of the asset
        parms: The updated status string
    */
    void updateStatus(std::string newStatus);
    /*
        Checks whether the asset is available for use 
        Returns true if the status is available and false otherwise
    */
    bool getAvailability()const;
    /*
        Logs a maintence event when a asset is updated
        param: the date the maintence was preformed
    */
    void logMaintenance(std::string date); 
    

    //Getters

    std::string getAssetID() const;
    std::string getName() const;
    std::string getStatus() const;
    std::string getLocation() const;
    std::string getLastMaintenance() const;

};










#endif