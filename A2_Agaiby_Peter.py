# ==========================================
# Name: Peter Agaiby
# Date: June 17, 2026
# Assignment: A2 - Guess the Secret Number
# ==========================================

# Ask for the player's name
name = input("Enter your name: ")

print("Welcome,", name)

# Set the secret number
secret_number = 50

# Get the player's guess
guess = int(input("Enter your guess: "))

# Calculate the distance
distance = abs(guess - secret_number)

# Compare the guess to the secret number
if guess > secret_number:
    print("Too high! The secret number is lower than", guess)
elif guess < secret_number:
    print("Too low! The secret number is higher than", guess)
else:
    print("You got it,", name + "!", secret_number, "is the secret number. Nice work!")

# Warm/cold hint based on distance
if distance == 0:
    print("Perfect guess!")
elif distance < 5:
    print("Burning hot!")
elif distance < 10:
    print("Hot!")
elif distance < 15:
    print("Warm!")
else:
    print("Cold!")

# Print the distance every time
print("You were", distance, "away from the secret number.")