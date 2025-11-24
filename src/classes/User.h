/**
 * @file User.h
 * @brief Declaration of the User class for the SEG Lab Management System.
 *
 * @author Ethan Short
 * @date October 28, 2025
 *
 * @supports E1-UR-02 (Roles/Permissions)
 * @supports E2-UR-01 (Login)
 * @supports E2-UR-02 (User Identification)
 * @supports E2-UR-03 (Profile Management)
 * @supports E6-UR-02 (Alerts)
 * @supports E6-UR-03 (Alerts)
 */

#pragma once // Prevents the header from being included multiple times

#include <string>
#include <list>

// Forward declarations to avoid circular dependencies.
// We only need to know that these classes exist to use pointers to them.
class Reservation;
class Alert;

/**
 * @class User
 * @brief Manages user data, authentication, permissions, and associations.
 *
 * Keeps track of each lab member’s role, responsibilities, and permissions.
 * Stores credentials for system access, completed forms, and pointers
 * to related Reservation and Alert objects.
 */
class User {
public:
    /**
     * @brief Constructor for the User class.
     * @param id A unique identifier for the user.
     * @param name The user's login username.
     * @param email The user's contact email.
     * @param role The user's assigned role (e.g., "Admin").
     */
    User(std::string id, std::string name, std::string email, std::string role);

    /**
     * @brief Virtual destructor for the User class.
     */
    virtual ~User();

    /**
     * @brief Verifies a user's password.
     * @param password The plain-text password to check.
     * @return true if the password matches the stored hash, false otherwise.
     */
    bool login(std::string username, std::string password);

    /**
     * @brief Logs the user out of the system (e.g., invalidates session).
     */
    void logout();

    /**
     * @brief Checks if the user has a specific permission.
     * @param perm The permission string to check for (e.g., "can_book_laser").
     * @return true if the user has the permission, false otherwise.
     */
    bool check_permission(std::string perm) const;

    /**
     * @brief Updates the user's email address.
     * @param new_email The new email address to set.
     * @return true if the update was successful.
     */
    bool update_email(std::string new_email);

    /**
     * @brief Changes the user's password after verifying the old one.
     * @param old_pass The user's current password.
     * @param new_pass The new password to set.
     * @return true if the password was successfully changed.
     */
    bool change_password(std::string old_pass, std::string new_pass);

    /**
     * @brief Links a new Reservation object to this user.
     * @param res A pointer to the Reservation to add.
     */
    void add_reservation(Reservation* res);

    /**
     * @brief Unlinks a Reservation object from this user.
     * @param res A pointer to the Reservation to remove.
     * @return true if the reservation was found and removed.
     */
    bool cancel_reservation(Reservation* res);

    /**
     * @brief Links a new Alert object to this user.
     * @param alert A pointer to the Alert to add.
     */
    void add_alert(Alert* alert);

    /**
     * @brief Marks a specific training or safety form as complete.
     * @param form_id The unique identifier for the completed form.
     */
    void mark_form_complete(std::string form_id);

    // --- Getters ---

    /**
     * @brief Gets the user's unique ID.
     * @return The user_id string.
     */
    std::string get_user_id() const;

    /**
     * @brief Gets the user's username.
     * @return The username string.
     */
    std::string get_username() const;

    /**
     * @brief Gets the user's email.
     * @return The email string.
     */
    std::string get_email() const;

    /**
     * @brief Gets the user's role.
     * @return The role string.
     */
    std::string get_role() const;

    /**
     * @brief Gets a read-only list of the user's reservations.
     * @return A const reference to the list of Reservation pointers.
     */
    const std::list<Reservation*>& get_reservations() const;

    /**
     * @brief Gets a read-only list of the user's alerts.
     * @return A const reference to the list of Alert pointers.
     */
    const std::list<Alert*>& get_alerts() const;


private:
    std::string user_id;         // Unique identifier
    std::string username;      // Login name
    std::string password_hash; // Hashed password
    std::string email;         // Contact email
    std::string role;          // User role (e.g., "Admin", "Researcher")
    std::list<std::string> permissions;     // List of specific action permissions
    std::list<std::string> completed_forms; // List of completed training/safety forms

    // Associations
    std::list<Reservation*> user_reservations; // Pointers to reservations made by this user
    std::list<Alert*> user_alerts;             // Pointers to alerts for this user
};
