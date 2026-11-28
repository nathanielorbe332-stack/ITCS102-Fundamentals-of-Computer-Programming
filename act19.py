from getpass import getpass
isLogin = False
loginAttempt = 0

u = "notnat"
p = "hellnah"

while isLogin == False:
    uname = input("Input USERNAME: ")
    pword = input("Input PASSWORD: ")

    if uname == u and pword == p:
        print("Successfully Login")
        print("Total Login Attempts ", loginAttempt)
    else:
        print("Login Failed")
        loginAttempt += 1