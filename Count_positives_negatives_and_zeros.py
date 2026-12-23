positive = negative = zero = 0
for i in range(10):
    n = float(input("Enter a number: "))
    if n > 0:
        positive += 1
    elif n < 0:
        negative += 1
    else:
        zero += 1

print("Positive:", positive)
print("Negative:", negative)
print("Zeros:", zero)