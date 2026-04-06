def numGenerator(n):
    for i in range(1, n + 1):
        yield i

def countSum(n):
    print(sum(numGenerator(n)))

def armstrong(a, b):
    for i in range(a, b + 1):
        digits = str(i)
        power = len(digits)
        total = sum(int(d) ** power for d in digits)
        
        if total == i:
            yield i

def printArmstrong(a, b):
    for num in armstrong(a, b):
        print(num)

while True:
    choice = input("1 - sum\n2 - armstrong number\n");
    if choice == "1":
        num = int(input("Enter a number: "))
        countSum(num)
    elif choice == "2":
        a = int(input("Enter the start of the range: "))
        b = int(input("Enter the end of the range: "))
        printArmstrong(a, b)
    else:
        print("Invalid choice. Please try again.")