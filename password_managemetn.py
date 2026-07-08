import random
import json
import string
class manage:
    def __init__(self):
        try:
            with open("Password.json" , "r") as f:
                self.storage=json.load(f)
        except FileNotFoundError:
            self.storage={}
    
    def save(self):
        with open("Password.json" , "w") as f:
            json.dump(self.storage , f)
    def save_pass(self):
        website=input("enter website: ")
        password=input("Enter password")
        self.storage[website]=password
        self.save()

    def create_pass(self):
        website=input("enter website name for which you have to create password: ")
        password=input("enter password you want to create: ")
        self.storage[website]=password 
        self.save()

    def generate_pass(self):
        website=input("enter website: ")
        chars=string.digits+string.ascii_letters+"#$%&"
        password="".join(random.choice(chars) for _ in range(8))
        self.storage[website]=password ## storage is dict so storing info
        self.save()
        return password
    
    def view(self):
        website=input("enter website: ")
        

        return self.storage[website]
    
    
    

    

obj=manage()
while True:
    print("1) Save password")
    print("2) Generate password")
    print("3) View password")

    
    choice=int(input("Enter you choice: "))
    if (choice==1):
        obj.save_pass()
        print("Password saved ")

    elif(choice==2):
        print("A) create your own pass \n B) generate password ")
        ans=input()
        if(ans=='A'):
            obj.create_pass()
        
        else:
            print( f" generated pass is{ obj.generate_pass()}")
    
    elif(choice==3):
        print(obj.view())
    


    


