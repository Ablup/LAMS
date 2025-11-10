#include "User.h"
#include <string>
#include <iostream>

// temp due to importing json would be difficult
User::User(std::string id, std::string name, std::string email, std::string role)
    : user_id(id), username(name), email(email), role(role) {

    if (name == "r_student") {
        this->password_hash = "correct_pass";
    } else if (name == "lam_user") {
        this->password_hash = "lam_pass";
    } else {
        this->password_hash = "";
    }
}

bool User::login(std::string username, std::string password) {
    // check both username and password
    return (username == this->username && password == this->password_hash);
}

std::string User::get_role() const {
    return this->role;
}

std::string User::get_user_id() const {
    return this->user_id;
}

std::string User::get_username() const {
    return this->username;
}

std::string User::get_email() const {
    return this->email;
}

void User::logout() {
}

bool User::check_permission(std::string perm) const {
    return false;
}

bool User::update_email(std::string new_email) {
    this->email = new_email;
    return true;
}

bool User::change_password(std::string old_pass, std::string new_pass) {
    // Stub
    if (old_pass == this->password_hash) {
        this->password_hash = new_pass;
        return true;
    }
    return false;
}

void User::add_reservation(Reservation* res) {
}

bool User::cancel_reservation(Reservation* res) {
    return true;
}

void User::add_alert(Alert* alert) {
}

void User::mark_form_complete(std::string form_id) {
}

const std::list<Reservation*>& User::get_reservations() const {
    return this->user_reservations;
}

const std::list<Alert*>& User::get_alerts() const {
    return this->user_alerts;
}