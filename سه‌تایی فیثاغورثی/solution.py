def pythagorean_triplet(n):
    if n < 3:
        print("Impossible")
        return
    
    # Find the Pythagorean triplet using O(n) algorithm
    for a in range(1, n // 3 + 1):
        b = (n * n - 2 * n * a) // (2 * n - 2 * a)
        c = n - a - b
        if a * a + b * b == c * c:
            print(a, b, c)
            return
    
    print("Impossible")

if __name__ == "__main__":
    n = int(input())
    pythagorean_triplet(n)

