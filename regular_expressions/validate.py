import re
email= input ("What's your email "). strip()

if re.search(".+@.+", email):
    print("Valid email")
else:
    print("Invalid email")