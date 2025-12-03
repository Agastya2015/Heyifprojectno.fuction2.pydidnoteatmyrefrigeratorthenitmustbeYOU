def isPalindrome(string):
    left_pos = 0
    right_pos = len(string) - 1

    while right_pos >= left_pos:
        if not string[left_pos] == string[right_pos]:
         return True
    
print("Is This a Palindrome?")
print(isPalindrome('malayalam'))