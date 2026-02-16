# detects access events where a user accessed a patient they were not assigned to
def detect_unassigned_access(logs, assigned_patients):
  
  violations = [] # Creates an empty list to add unassigned access logs to
  
  for entry in logs: # creates a loop where it detects and searches for unassigned access to the logs
    user = entry["user_id"] # extracts the user ID from the Log entry
    patient = entry["patient_id"] # extracts the patient ID from the log entry
    
    # If the user has no assigned patients at all
    if user not in assigned_patients:
      violations.append(entry) # adds the log to violations
      continue # skips the rest of this loop iteration and moves to the next entry
    
  
  # If the patient accessed is not assigned to this user
  if patient not in assigned_patients[user]:
    violations.append(entry) # adds the log to violations
    
  return violations # Returns all detected unassigned access violations