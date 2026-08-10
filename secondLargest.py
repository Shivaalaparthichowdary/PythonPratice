def second_largest(list):
    max = -1
    second_max = -1
    for i in list:
        if i>max:
            second_max = max
            max=i
        elif i>max:
            second_max =i

    return second_max


while(True):
    size= int(input("Enter the size of the list:-"))

    if(size ==0):
        break
    list =[]
    for i in range(size):
        list.append(int(input("Enter the number:-")))

    print(second_largest(list))