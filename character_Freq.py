def char_freq(word):
  dict ={}
  for i in range(len(word)):
      if word[i] in dict:
         dict[word[i]]+=1
      else:
        dict[word[i]]=1
  return dict




while(True):
   word = input("Enter the word:-")
   if(word ==""):
    break
   print(char_freq(word))
