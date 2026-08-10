def RemoveDuplicates(list):
    newlist=[]
    for i in list:
        if i not in newlist:
            newlist.append(i)
    print("The list after removing duplicates is:", newlist)

while(True):

    list =[]
    size = int(input("Enter the size of the list:-"))
    if size<=0:
        break

    for i in range(size):
        ele = int(input("Enter the element:"))
        list.insert(i,ele)

    RemoveDuplicates(list)