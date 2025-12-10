# by Kami Bigdely
# Replace magic numbers with named constants

# Constants
COULOMB_CONSTANT = 8.9875517923 * 1e9  # N⋅m²/C² (Coulomb's constant)
EVEN_DIVISOR = 2  # Used to check if a number is even or odd

# First Section
# Given two point charges, calculate the electric force exerted on them.
q1 = int(input('Enter a value of charge q1: '))
q2 = int(input('Enter a value of charge q2: '))
distance = int(input("Enter the distance between two charges: "))
force = COULOMB_CONSTANT * q1 * q2 / (distance ** 2)
print("Electric Force between q1 and q2 is: ", force, "Newton")

# Second Section
num = int(input('Enter an integer number: '))
if num % EVEN_DIVISOR == 0:
    print(num, "is an even number.")
else:
    print(num, "is an odd number.")