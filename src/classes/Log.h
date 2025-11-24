/** 
 * Name: Gavi Fifer
 * Date: 10/28/25
 * Description: This class handles logging of user events and activities within the application.
**/

#include <string>

class Log {
private:
    // The unique identifier for an individual log
    std::string log_id;

    // The date and time at which the event occured
    std::string timestamp;

    // The unique identifier for the active user during the log’s creation 
    std::string user_id;

    // The description of the event the log is recording
    std::string event_description;

public:
    // Initializes a Log instance and populates with the passed parameters 
    void init_log(const std::string& id, const std::string& time, const std::string& user, const std::string& description); 

    // Returns the value of log_id 
    std::string get_log_id() const;

    // Returns the value of timestamp 
    std::string get_timestamp() const;

    // Returns the value of user_id 
    std::string get_user_id() const;

    // Returns the value of event_description 
    std::string get_event_description() const;

    // Returns all the values as a single formated string
    std::string get_log_all() const;
};
