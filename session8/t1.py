#TASK 1. 
#<p>Write 'password_checker.py' that asks for a password and prints its length with `len()`, its first character, 
# its last character using index -1, and the password written backwards using slicing. Test with 'Tops@2026'.
# Hint: The slice `text[::-1]` reverses a string.</p>

password = (input("Enter a password : "))

print("Length of password : ",len(password))
print("First character of password :",password[0])
print("Last character of password :",password[-1])
print("Reversed of password :",password[::-1])