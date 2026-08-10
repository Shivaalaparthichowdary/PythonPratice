def maximum(list):

    max =-1
    for i in range(len(list)):
      if list[i]>max:
        max=list[i]
    
    print("The maximum element in the list is:", max)



while(True):

    list =[]
    size = int(input("Enter the size of the list:-"))
    if size<=0:
        break

    for i in range(size):
        ele = int(input("Enter the element:"))
        list.insert(i,ele)

    maximum(list)
