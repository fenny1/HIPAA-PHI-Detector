# Import the pyplot module from matplot lib for creating graphs
import matplotlib.pyplot as pyplot


# Displays a bar char of users vs patient count
def visualize_user_access(user_patients):
  
  
  users = []  # Creates an empty list to store user IDs
  
  counts = [] # creates an empty list to store how many patients each user accessed
  
  
  # loop through each user and their set of patients
  for user, patients in user_patients.items():
    users.append(user) # adds the user ID to the users list
  
    counts.append(len(patients)) # adds the number of patients accessed to the counts list
    
  plt.bar(users, counts) # Create a bar chart using users on the x-axis and counts on the y-axis
  
  plt.xlabel("User ID") # Label for the x-axis
  
  plt.ylabel("Patient Access per User") # label for the y-axis
  
  plt.show() # displays the chart on the screen