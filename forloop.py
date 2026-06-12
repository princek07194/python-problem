# nums=(1,4,9,16,25,36,49,64,81,100)
# idx =0
# x=36
# for idx el in nums:
#     if(el==x):
#         print("number found at index",idx)
#     idx+=1
nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
idx = 0
x = 36
for el in nums:
    if el == x:
        print("number found at index", idx)
        break  # Loop ko turant rokna chahiye
    idx += 1  # Index ko har iteration me badhna chahiye
