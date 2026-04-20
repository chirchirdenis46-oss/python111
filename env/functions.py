"""
- parametorized (take params)
- non-parameterized
- lambda

"""
# parameterized one
def greetings(name,age):
    print(f"happy B-Day{name},you are official{age}yrs old")

#calling the function
#greetings("grace",12)

#non-paramerized
def welcomemessage() :
    print("good morning deepseek")

 # wellcomemessage()

 # lambda => anonymous function

results = lambda x : x*100
login_user_name = lambda text: text.upper()
print(results(56))
print(login_user_name("denis"))
    






