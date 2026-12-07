#UsernameAndPassword.py


"""This program reads a text file of usernames and passwords and then uses that database to log in users."""

accounts = {}

with open("UAP.text", mode = "r") as UAP:
    for record in UAP:
        username, password = record.split()
        accounts[username] = password
        
username = input("Username:")

if username in accounts:
    password = input("Password:")
    
    if password == accounts[username]:
        print("Login Successful.")
    
    else:
        print("Invalid password.")
        
else:
    print(f"{username} is not found.")