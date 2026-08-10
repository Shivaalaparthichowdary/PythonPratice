def reverse_word(word):
    reverse =""
    for i in word:
        reverse =i +reverse
    print(reverse)
while(True):
    word = input("Enter the word to reverse:-")
    if word=="":
        break
    else :
        reverse_word(word)