# Q1. Read a number; print whether it is positive, negative or zero.
n = int(input("Number: "))
if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")

# Q2. Read a year; print whether it is a leap year.
y = int(input("Year: "))
if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")

# Q3. Read n; print the sum of 1 to n using a loop.
n = int(input("n: "))
total = 0
for i in range(1, n + 1):
    total += i
print("Sum:", total)

# Q4. Read n; print its multiplication table up to 10.
n = int(input("n: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)

# Q5. Read a number; count its digits.
n = abs(int(input("Number: ")))
count = 1
while n >= 10:
    n //= 10
    count += 1
print("Digits:", count)
