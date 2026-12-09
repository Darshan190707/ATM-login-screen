

correct_pin = "1234"
attempts = 0
max_attempts = 3

print("================================")
print("       WELCOME TO ATM")
print("================================")

while attempts < max_attempts:

    pin = input("\nEnter your ATM PIN: ")

    if pin == correct_pin:
        print("\nLogin Successful!")
        print("Thank you for choosing our ATM.")
        break

    else:
        attempts += 1

        print("\nIncorrect PIN!")

        if attempts == max_attempts:
            print("\nACCOUNT LOCKED!")
            print("Too many incorrect PIN attempts.")
        else:
            print("Attempts remaining:", max_attempts - attempts)

print("\n================================")
