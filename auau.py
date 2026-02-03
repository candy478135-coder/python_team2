user_name="Ni Ki"
user_pass="5678"
name=input("Enter User name:\n")
password=input("Enter password:\n")

if user_name== name and user_pass == password:
    print(f"Welcome {name},your Login")
else:
    print("Incorrect user name or password, Please try again!")