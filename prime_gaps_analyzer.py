def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

print("                     Prime Gaps Analyzer                    ")
print("------------------------------------------------------------")

limit = int(input("\nEnter the upper limit to find primes: "))

primes = [n for n in range(2, limit+1) if is_prime(n)] # Generate primes

gaps = [primes[i+1] - primes[i] for i in range(len(primes)-1)] # Calculate gaps

print(f"\nPrimes up to {limit}:")
print(primes)

print("\nGaps between consecutive primes:")
print(gaps)

if gaps:
    print(f"\nMaximum gap: {max(gaps)}")
    print(f"Minimum gap: {min(gaps)}")
else:
    print("Not enough primes to calculate gaps.")
