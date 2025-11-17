#include <string>
#include <reservation.h>

// CONSTRUCTORS
reservation::reservation(std::string maker, std::string start, std::string end, std::string loc)
    : reservation_maker(maker), time_start(start), time_end(end), place(loc) {
}

// GETTERS
std::string reservatition::get_reservation_maker() const {
    return reservation_maker;
}

std::string reservation::get_time_start() const {
    return time_start;
}

std::string reservation::get_time_end() const {
    return time_end;
}

std::string reservation::get_place() const {
    return place;
}

std::list <Alert*> reservation::get_alerts() const {
    return alerts;
}

std::list <Asset*> reservation::get_booked_assets() const {
    return booked_assets;
}

// SETTERS
std::string reservation::set_reservation_maker(string user) const {
    reservation_maker = user;
    return;
}

std::string reservation::set_time_start(string time) const {
    time_start = time;
    return;
}

std::string reservation::set_time_end(string time) const {
    time_end = time;
    return;
}

std::string reservation::set_place(string location) const {
    place = location;
    return;
}

std::list <Alert*> reservation::set_alerts(std::list <Alert*> new_alerts) const {
    alerts = new_alerts;
    return;
}

std::list <Asset*> reservation::set_booked_assets(std::list <Asset*> assets) const {
    booked_assets = assets;
    return;
}

// METHODS
std::string reservation::make_reservation(user* reservation_maker) {
    // To be implemented
}

std::list <Asset*> reservation::set_reminder(user* current_owner) {
    // To be implemented
}