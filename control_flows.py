"""
- if..else
- if..elif..else
- match..case

"""

a =10 
b = 20

# if(a<=10):
#     print("less than or equal to 10")
# else:
#     print("greater than 10...")

# if (a == 5):
#     print("value is 5")
# elif( a >5 and a <10):
#     print("value is between 5 and 10 but not 5 or 10")
# elif( a >=5 and a <=10):
#     print("value is between 5 and 10 inlcusive 5 or 10")
# else:
#     print("it is a number")
 
loginState = "isLdIn"

match loginState:
    case "isLoggedIn":
        print("Logout!")
    case "isLoggedOut":
        print("Login!")
    case "passwordReset":
        print("Reset Password!")
    case _:
        print("No status!!")
