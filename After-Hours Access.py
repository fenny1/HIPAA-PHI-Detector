# Import the datetime class so we can work with timestamps
from datetime import datetime


# This function detects log entries that occur outside normal working hours
def detect_after_hours_access(logs, start_hour=7, end_hour=19):

    # Create an empty list to store after-hours access events
    after_hours_events = []

    # Loop through each log entry in the logs list
    for entry in logs:

        # Convert the timestamp string into a datetime object
        # The format must match the timestamp in the CSV exactly
        timestamp = datetime.strptime(
            entry["timestamp"], "%Y-%m-%d %H:%M:%S"
        )

        # Extract just the hour (0–23) from the timestamp
        hour = timestamp.hour

        # Check if the access happened before start_hour or after end_hour
        if hour < start_hour or hour >= end_hour:

            # If it was after-hours, add the entry to the list
            after_hours_events.append(entry)

    # Return all detected after-hours access events
    return after_hours_events
