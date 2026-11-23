
# 1. Check legal age

age = int(input("Enter your age: "))

if age >= 18:
    print("You are legally an adult.")
else:
    print("You are not legally an adult yet.")


# 2. Draw a hollow square using nested for loops
print('****************************************')


for i in range(7):
    for j in range(7):
        if i == 0 or i ==  6 or j == 0 or j == 6:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()


# 3. Check even, odd and prime numbers using while
''''
i == 0	سطر اول باشد.
i == n - 1	سطر آخر باشد.
j == 0	ستون اول باشد.
j == n - 1	ستون آخر باشد.
'''
print('****************************************')
number = int(input("Enter a number: "))

i = 1

while i <= number:

    if i == 1:
        print(i, "is neither prime nor composite.")

    else:
        if i % 2 == 0:
            print(i, "is even.")
        else:
            print(i, "is odd.")

        prime = True
        j = 2

        while j < i:
            if i % j == 0:
                prime = False
                break
            j += 1

        if prime:
            print(i, "is prime.")

    i += 1
