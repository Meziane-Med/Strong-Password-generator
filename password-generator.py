import secrets  # Used for generating cryptographically secure random numbers
import string   # Contains collections of characters (like letters, digits, punctuation)

def generate_strong_password(length):
    # Create an alphabet containing all possible characters for the password
    # string.ascii_letters provides 'a-z' and 'A-Z'
    # string.digits provides '0-9'
    # string.punctuation provides special characters like '!@#$%'
    alphabet = string.ascii_letters + string.digits + string.punctuation
    
    # Generate the password by choosing a secure random character from the alphabet 'length' times
    # and join them together into a single string
    password = ''.join(secrets.choice(alphabet) for _ in range(length))
    
    return password

# Function to get a valid password length from the user
def get_password_length():
    while True:
        try:
            # int() is used to convert the input string into an integer number
            length = int(input("Enter the size of the password: "))
            
            # Check if the length is a valid number (> 2)
            if length <= 2:
                print("Please enter a number greater than 2.")
            else:
                return length
        except ValueError:
            # Handle the error if the user enters something that is not a number
            print("Invalid input! Please enter a valid number.")

# Get the initial password length
password_length = get_password_length()

# Loop to keep generating passwords as long as the user wants
while True:
    # Call the function to generate the password
    secure_password = generate_strong_password(password_length)
    
    # Print the generated password
    print("\nYour strong password is:", secure_password)
    
    # Ask the user if they want to generate another password
    another = input("\nDo you want to generate another password? (y/n): ").strip().lower()
    
    if another == 'y':
        # Ask if they want a different size for the new password
        change_size = input("Do you want to change the size of the password? (y/n): ").strip().lower()
        if change_size == 'y':
            password_length = get_password_length()
        # If no, loop continues with the same password_length
    else:
        print("Exiting... Goodbye!")
        break  # Exit the loop and end the program