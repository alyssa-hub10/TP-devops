def login(user, password):
return user == "admin" and password == "123"
if __name__ =="__main__":
print login("admin"," 123")
