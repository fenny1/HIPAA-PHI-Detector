from sklearn.ensemble import IsolationForest # Imports the IsolationForest algorithm from scikit-learn

# Detects users who are accessing an unusual number of patients
def ml_anomaly_detection(user_patients):
  
  data = [] # Holds the number of patients each user accessed
  
  users = [] # Keeps track of the order of users, so we know which predictions belong to whom
  
  
  # converts the dictionary into a list of numbers
  for user, patients in user_patients.items():
    
    users.append(user) # # keeps the user ID
    
    data.append([len(patients)]) # stores the number of unique patients accessed as a list
    
    
  # Creates an Isolation Forest model
  # Isolation Forest is an algorithm that finds outliers in data
  model = IsolationForest(contamination=0.2)
  predictions = model.fit_predict(data) # contimation=0.2 means we expect ~20% of users to be anomalies 
  
  anomalies = [] # converts the predictions into a list of user IDs flagged as anomalies
  
  for i, prediction in enumerate(predictions):
    if prediction == -1: # If the user is flagged as an anomaly 
      anomalies.append(users[i]) # Adds flagged user to users list
      
  return anomalies