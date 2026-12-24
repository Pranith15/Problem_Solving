def palindrome(n):
    org_num = n
    rev = 0
    while n > 0:
        digit = n%10
        rev = rev*10 + digit
        n = n//10
    if org_num == rev:
        return True
    else:
        return False
n = int(input())
result = palindrome(n)
print(result)