print("======================")
print("BITWISE SWAP CHALLENGE")
print("======================")

#part 1 Swap without a third variable

a = 14
b = 26

print("Part 1 : Swap without a Third Variable")
print("Before Swap:")
print("a =", a)
print("b =", b)

a = a + b
b = a - b
a = a - b

print("After Swap:")
print("a =", a)
print("b =", b)

#part 2 XOR swap
x = 17
y = 29

print("Part 2: XOR Swap")
print("Before XOR swap:")
print("x =", x)
print("y =", y)

#part 3 Left shift doubles the number
number = 7
print("Part 3: Left Shift doubles the number")
print("Original number:", number)
print(number, "<< 1 =", number << 1)
print(number, "<< 2 =", number << 2)
print(number, "<< 3 =", number << 3)
print(number, "<< 4 =", number << 4)

print("Each left shift multiplies the number by 2.")
#part 4 XOR for sign detection
num1 = -2
num2 = 8

print("Partt 4: XOR for sign detection")
print("num1 =", num1)
print("num2 =", num2)

if (num1 < 0) ^ (num2 < 0):
    print("The numbers have different signs.")
else:
    print("The numbers have the same sign.")

#part 5 Divide without /
dividend = 25
divisor = 4

quotient = 0
remainder = dividend
while remainder >= divisor:
    remainder = remainder - divisor
    quotient = quotient + 1
print("Part 5: Divide without /")
print("Dividend:", dividend)
print("Divisor:", divisor)
print("Quotient:", quotient)
print("Remainder:", remainder)

#final summary
print("==============================")
print("BITWISE SWAP CHALLENGE SUMMARY")
print("==============================")
print("Swap without third variable uses addition and subtraction.")
print("XOR swap uses the ^ operator to swap values.")
print("Left shift doubles a number.")
print("XOR can help detect different signs.")
print("Division can be done using repeated subtraction.")
print("==============================")