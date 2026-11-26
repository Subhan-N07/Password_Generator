import random
import string

charValues = string.ascii_letters + string.digits + string.punctuation 

password_length = 12

#list comprehension [function for i in range(n)]
password ="".join([random.choice(charValues) for i in range(password_length)])

# for i in range(password_length):
#   password+= random.choice(charValues)

print("Your generated password = ",password)
  
