# A = int(input("A :"))
# G = input("M/F :")
# if((A == 1 or A == 2) and G == "M"):
#     print("fee is 100")
# elif(A == 3 or A == 4 or G == "F"):
#     print("fee is 200")
# elif(A == 5 and G == "M"):
#     print("fee is 300")
# else:
#     print("No fee")

# n=548
# sum=0
# while n>0:
#     digit=n%10
#     sum+=digit
#     n=n//10

# print("sum of digit is = ",sum)


s="abbccdde"
for ch in s:
    if s.count(ch)==1:
        print(ch)
        break  