# Flags users who accessed significantly more patients than average

def flag_high_volume_users(user_patients, multiplier=2):
  
  patient_counts = [] # converts the patient counts into a list of numbers
  
  for patients in user_patients.values(): # loops through each set of patients in the dictionary
    patient_counts.append(len(patients)) # adds the number of unique patients in the dictionary
    
  average = sum(patient_counts) / len(patient_counts) # Caluclates the average number of patients accessed per users
  
  suspicious_users = {} # Creates an empty dictionary to store suspicious users
  
  for user, patients in user_patients.items(): # Loops through each user and their accessed patients
    if len(patients) > average * multiplier: # Checks if this user accessed more patients than the threshold
      suspicious_users[user] = len(patients) # stores the users and their patient count in the dictionary
        
  return suspicious_users # Returns the dictionary of suspicious users