for num in range(1, 6):
    print(num)

people = ["Kevin", "Creed", "Jim"]
for person in people:
    print(f"{person} was in The Office.")

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
total_sum = 0
for num in nums:
    total_sum += num
    if total_sum > 10:
        break
print(total_sum)

# Find the primes with a flag variable
for n in range(2, 10):
    prime = True
    for x in range(2, n):
        if n % x == 0:
            prime = False
            print(f"{n} is not prime")
            break
    if prime:
        print(f"{n} is prime!")

# Find the primes with the else block instead
for n in range(2, 10):
    for x in range(2, n):
        if n % x == 0:
            print(f"{n} is not prime")
            break
    else:
        print(f"{n} is prime!")
