import getpass
print("Password Strength Analyzer")
password=getpass.getpass("Enter your password:")
missing=[]
length=len(password)
print("Password length:",length)
if len(password)>=8:
   print("password has a good length")
else:
   print("password is too short")
   missing.append("8 characters")
has_uppercase=False
for char in password:
    if char.isupper():
       has_uppercase=True
if has_uppercase:
     print("Password contains an uppercase letter")
else:
     print("Password needs an uppercase letter")
     missing.append("uppercase letter")
has_lowercase=False
for char in password:
    if char.islower():
       has_lowercase=True
if has_lowercase:
     print("Password contains an lowercase letter")
else:
     print("Password needs a lowercase letter")
     missing.append("lowercase letter")
has_number=False
for char in password:
    if char.isdigit():
       has_number=True
if has_number:
     print("Password contains a number")
else:
     print("password needs a number")
     missing.append("number")
special_characters="!@#$%^&*?()"
has_special=False
for char in password:
    if char in special_characters:
       has_special=True
if has_special:
    print("Password contains a special character")
else:
    print("Password needs a special character")
    missing.append("special character")
score=0
if length>=8:
   score=score+1
if has_uppercase:
   score=score+1
if has_lowercase:
   score=score+1
if has_number:
   score=score+1
if has_special:
   score=score+1
print("Password score:",score,"/5")
if score<=2:
   print("Password strength:WEAK")
elif score<=4:
   print("Password strength:MEDIUM")
else:
   print("Password strength:STRONG")
if missing:
     print("Missing:",missing)
if score<5:
   print("suggestion:Add", ",".join(missing))
