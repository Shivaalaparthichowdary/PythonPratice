def checkPalindrome(word):
    left =0
    right=len(word)-1
    while(left<right):
        if(word[left]!=word[right]):
            return False
        left+=1
        right-=1
    return True

while(True):
    word = input("Enter a word to check if it's a palindrome :-")
    if(word==""):
        break
    print(checkPalindrome(word))