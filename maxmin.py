a=int(input("Enter the first number :"))

b=int(input("Enter the second  number :"))

c=int(input("Enter the third number :"))
#find the minimum of number 
if(a<b and b<c):
    print("a is minimum element in the list :")
elif(a>b and b>c):
    print("b: is gretest number :")
elif(b>a and b>c):
    print("b is freatest number")
else:
    print("c is greatest number ")