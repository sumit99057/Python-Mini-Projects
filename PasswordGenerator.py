import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    return password

print("--- Secure Password Generator ---")
size = int(input("Password ki length kitni honi chahiye? "))
print(f"Aapka naya password: {generate_password(size)}")
