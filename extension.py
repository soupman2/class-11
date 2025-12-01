num=int(input("enter a number: "))
length=len(str(num))
sum=0
temp=num
while temp>0:
    digit= temp % 10
    sum+= digit**length
    temp//=10

if sum == num:
    print("num is armstrong number")
else:
    print("num is not armstrong number")