<<<<<<< HEAD
def login(user,password):
return bool(user,password)
if _name__=="__main__":
login("admin", "123")
=======
def login(user, password):
return user == "admin" and password == "123"
if __name__ =="__main__":
print login("admin"," 123")
>>>>>>> feature/login
