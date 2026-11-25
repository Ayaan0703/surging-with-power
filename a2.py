input("Power of 4: n % 3 == 1  Power of 8: n % 7 == 1. Press enter: ")
print("16 binary", bin(16)[2:], "16 % 3 =", 16 % 3,"Power of 4: YES")
print("8 binary", bin(8)[2:], "8 % 7 =", 8 % 7,"Power of 8: YES")

n = int(input("Enter a number (try 32 or 64): "))
guess = input("Is" + str(n) +"a power of 4? (yes/no): ")
input("Check n % 3 == 1. Press enter: ")
is_pow4 =  n>0 and (n &(n-1)) == 0 and n % 3 ==1
if is_pow4:
    print("",n,"binary", bin(n)[2:]," power of 4: Yes   your guess: ")
else:
    print("",n,"binary", bin(n)[2:]," power of 4: No   your guess: ")
