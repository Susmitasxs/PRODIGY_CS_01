import re
#password input
password = input("Enter your password: ")
#check length
if len(password) < 8:
    print("Password too short. Use at least 8 characters.")   
#uppercase letter check
if not re.search("[A-Z]", password):
    print("Add at least one uppercase letter.")
#lowercase letter check    
if not re.search("[a-z]", password):
    print("Add at least one lowercase letter.")
#number check    
if not re.search("[0-9]", password):
    print("Add at least one number.")
#special character check    
if not re.search("[!@#$%^&*(),.?\":{}|<>]", password):
    print("Add at least one special character.")
score = 0
if len(password) >= 8: score += 1
if re.search("[A-Z]", password): score += 1
if re.search("[a-z]", password): score += 1
if re.search("[0-9]", password): score += 1
if re.search("[!@#$%^&*(),.?\":{}|<>]", password): score += 1
#final result
if score <= 2:
    print("Weak password ❌")
elif score == 3 or score == 4:
    print("Moderate password ⚠")
else:
    print("Strong password ✅")
