# Authentication
# Azhi Amin
# 1/10/2025
# OCR AS Computer Science

import time

#User enters the username
def username():
    try:
        username = input("Username: ")
        return username
    except Exception as e:
        print("Error occurred:",e)
#User enters the password
def password():
    try:
        password = input("Password: ")
        return password
    except Exception as e:
        print("Error occurred:",e)

#Checks if the username and password is correct.
def UserPassCheck(username2,password2,attempts):
    try:
        while username2 != "admin" or password2 != "password":
            attempts -= 1
            if username2 == "admin" and password2 == "password":
                print("Accessed granted. Welcome, admin.")
            elif attempts <= 0:
                print("Too many attempts, please wait one minute")
                time.sleep(60)
                attempts = 5
            elif username2 != "admin" or password2 != "password":
                print("Username or password is incorrect. Please try again.")
                username2 = username()
                password2 = password()
        if username2 == "admin" and password2 == "password":
            print("Accessed granted. Welcome, admin.")
    except Exception as e:
        print("Error occurred:",e)


#Prompts user to input in a username and password until they run out of attempts
def main():
    try:
        username2 = ""
        password2 = ""
        attempts = 5
        
        username2 = username()
        password2 = password()
        UserPassCheck(username,password,attempts)
    except Exception as e:
        print("Error occurred:",e)

#program starts here
if (__name__ == "__main__"):
    main()
