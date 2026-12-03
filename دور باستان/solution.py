n = int(input())
s = input().strip()

if s[0] == 'T' or s[-1] == 'T':
    print(0)
else:
    dp = [0] * n
    dp[0] = 1
    
    for i in range(1, n):
        if s[i] == 'T':
            dp[i] = 0
            continue
        ways = 0
        if i - 1 >= 0 and s[i - 1] != 'T':
            ways += dp[i - 1]
        if i - 2 >= 0 and s[i - 2] != 'T':
            ways += dp[i - 2]
        if i - 3 >= 0 and s[i - 3] != 'T':
            ways += dp[i - 3]
        dp[i] = ways
    
    print(dp[-1])
