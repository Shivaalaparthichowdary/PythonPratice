
def factorial(num):
    ans=1
    for i in range(1,num+1):
        ans=ans*i
    return ans
        


while(True):
    num = int(input("Enter a number:-"))
    if num <0:
        break
    else:
        print(factorial(num))