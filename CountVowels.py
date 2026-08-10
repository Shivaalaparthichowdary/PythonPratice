def count_vowels(word):
    vowels=set("aeiouAEIOU")
    count =0
    for i in word:
        if i in vowels:
            count+=1
    return count

while(True):
    word = input("Enter the word:-")
    if word =="":
        break
    else:
        print(count_vowels(word))