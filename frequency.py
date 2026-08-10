
def frequenctycount(list):
    dict ={}
    for i in list:
        if i in dict:
            dict[i] +=1
        else:
            dict[i]=1
    return dict

while(True):
    num = int(input("Enter the list size :-"))
    if(num==0):
        break
    list = []
    for i in range(num):
        list.append(int(input("Enter the number:-")))

    print(frequenctycount(list))
    