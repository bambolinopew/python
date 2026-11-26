import random
num=random.randint(1,50)
print(f"Generator number: {num}")
if num % 2==0:
    print(f"{num} is an even number.")
else:
    print(f"{num} is an odd number.")
