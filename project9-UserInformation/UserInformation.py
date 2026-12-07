
#UserInformation.py


"""This program displays the user's name and address."""

class UserInformation:
    """UserInformation class will be used to store and print the UserFirstName, UserLastName, UserStreetAddress, UserTown, UserState, and UserEmail."""
    
    def __init__(self, first, last, street, town, state, email):
       
       self.UserFirstName = first
       self.UserLastName = last
       self.UserStreetAddress = street
       self.UserTown = town
       self.UserState = state
       self.UserEmail = email
       
       
    def DisplayName(self):
        print(f"{self.UserLastName}, {self.UserFirstName}".upper())
        
    def DisplayAddress(self):
        print(f"{self.UserStreetAddress}".upper())
        print(f"{self.UserTown}, {self.UserState}".upper())
        
count = 0
first = ""

while first.upper() != "STOP":
    print("Enter STOP to end. Press any key + ENTER to continue.")
    first = input("Enter your first name:")
    
    if first.upper() != "STOP":
        last = input("Enter your last name:")
        street = input("Enter your street address:")
        town = input("Enter your town:")
        state = input("Enter your state:")
        email = input("Enter your email address:")
        
        
        user = UserInformation(first, last, street, town, state, email)
        
        count += 1
        
        print()
        print(f"User {count}:")
        user.DisplayName()
        user.DisplayAddress()
        print(user.UserEmail)
        print()
