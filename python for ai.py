#def hello():
 #   print("hello world")


#def main():
#    hello()

#main()

#from os import write


#name1 = "jane"
#name2 = "john"

#def greet(name):
 #   print(f"Hello, {name.title()}!")

#def main():
 #   while True:
#        greeting = input("Enter your name (Jane, John or quit): ").strip().lower()

  #      if greeting == "quit":
 #           break

   #     for name in [name1, name2]:
   #         if greeting == name:
   #             greet(name)
   #             break
   #     else:
   #         print("Please enter a valid name.")

#main()

char= "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+-=[]|;:',.<>?/`~"
passwor = ""


def loadpass():
    try:
        with open("password.txt", "r") as file:
            password = file.read()
            print(f"Old password is: {password}")
    except FileNotFoundError:
        print("No old password found.")

def savepass(write):
    with open("password.txt", "w") as file:
        file.write(write)

def password():
    while True:
        if len() < 8:
            print("Password must be at least 8 characters long.")
            break
        if not any(char.isupper() for char in write):
            print("Password must contain at least one uppercase letter.")
            break
        if not any(char.islower() for char in write):
            print("Password must contain at least one lowercase letter.")
            break
        if not any(char.isdigit() for char in write):
            print("Password must contain at least one number.")
            break
        if not any(char in "!@#$%^&*()_+-=[]|;:',.<>?/`~" for char in write):
            print("Password must contain at least one special character.")
            break
  
def menu():
    print("1. update password")
    print("2. show old password")
    print("3. exit")

def main():

    word = input("chose a option from the menu: ")
    menu()

    if word == "1":
        write = input("Enter a password, Password must be at least 8 characters long and contain at least one uppercase letter, one lowercase letter, one number, and one special character: ")
        password()
        print(f"Password is {write}")
    if word == "2":
        loadpass()
    if word == "3":
        print("Exiting the program.")
        exit()
main()