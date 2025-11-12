print("Prime numbers between 1 and 100 are:")
count = 0
for num in range(2, 101): 
    for i in range(2, num): 
        if num % i == 0:     
            break
    else:
        print(num, end=" ")  
        count += 1

print("\nTotal primes =",count)
