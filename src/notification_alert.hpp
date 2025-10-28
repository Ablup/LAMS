/**
 * Author: Brendon Wong
 * Date: 10/28/25
 * Purpose: The primary responsibilities for this class are to create, manage and deliver alerts to users within the application.
 * 
**/


#include <string>

class Alert{
    private:
        int alert_id;           // Unique identifier for each alert
        bool is_read = false;   // Keeps track of read status

    public:
        std::string title;      // Short header for alert
        std::string message;    // Full message explaining the alert
        std::string alert_type; // Type of alert (info, warning, communication, flags, etc)

        // Constructor
        Alert(int id, const std::string& title, const std::string& message, const std::string& type);

    // Methods
    void send_alert();
    void mark_as_read();
    void dismiss();
    std::string to_string() const;
};
