user_input = input("Enter a number to check (or type 'exit' to quit): ")

while user_input != "exit":

    num = int(user_input)
    num_digits = len(user_input)
    total = 0
    temp = num

    while temp > 0:
        digit = temp % 10
        total += digit ** num_digits
        temp //= 10

    if total == num:
        print(f"{num} is an Armstrong number.\n")
    else:
        print(f"{num} is NOT an Armstrong number.\n")
    user_input = input("Enter a number to check (or type 'exit' to quit): ")
