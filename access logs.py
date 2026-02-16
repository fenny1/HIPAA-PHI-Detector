import csv #imports the csv module so we can read CSV files
from collections import defaultdict # Import defaultdict so we can create dictionaries with default values

LOG_FILE = "access_logs.csv" # Stores the name of the CSV Log file as a constant

def load_access_logs(file_filepath): # Function to load access logs from a CSV file
  
  logs = [] # creates an empty list to store each row from the CSV file
  
  # Opens the CSV file in read mode
  # newLine = "" preents extra lines on some systems
  with open(file_path, newline"") as csvfile:
    reader = csv.DictReader(csvfile) # Create a CSV reader that turns each row into a dictionary
    
    for row in reader: # Loops through each row in the CSV file
      logs.append(row) # Adds the row dictionary to the Logs list
      
  return logs # returns the list of log entries

def count_patients_per_user(logs): # Function to count how many unique patients each user accessed
  
  # Creates a dictionary where:
  # - keys are user IDs
  # - values are sets (sets automatically avoid duplicates)
  user_patients = defaultDict(set)
  
  for entry in logs: # Loops through each Log entry
    user_id = entry["user_id"] # Gets the user ID from the Log entry
    patient_id = entry["patient_id"] # Gets the patient ID from the log entry
    
    user_patients["patient_id"] # Adds the patient ID to the user's set of patients'
    
  return user_patients # returns the dictionary mapping users to unique patients
  

if __name__ == "__main__":
  logs = load_access_logs(LOG_FILE)
  user_patients = count_patients_per_user(log)
  
  for user, patients in user_patients.items():
    print(f"User {user} accessed {len(patients)} unique patients")