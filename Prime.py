
def checkPrime(num):
   if num<2:
    return False
   if num==2:
      return True
   if num%2==0:
      return False
   for i in range(3, int(num**0.5) +1,2):
      if num%i==0:
         return False
   return True

while(True):
    num =int(input("Enter a number:-"))
    if(num<=0):
        break
    else:
        print(checkPrime(num))