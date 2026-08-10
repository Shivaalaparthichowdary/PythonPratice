def fibonacci(n):
    n1 =0
    n2 =1
    for i in range(0,n):
        ans = n1+n2
        print(ans)
        n1=n2
        n2 =ans
       
while(True):
    num = int(input("Enter a number:-"))
    if num< 0:
        break
    else:
       fibonacci(num)