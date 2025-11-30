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

bool Asset::is_low_stock() const {
    return asset_quantity < asset_threshold;
}


