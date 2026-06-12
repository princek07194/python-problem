# def fact(n):
#     if(n == 1 or n==0):
#         return 1
#     return fact(n-1)*n
# print(fact(6))
def calc_sum(n):
    if(n==0):
        return 0
   
    return calc_sum(n-1) + n
total=calc_sum(5)
print(total)
# def calc_sum(n):
#     if n == 0:
#         return 0  # Fix: return 0 instead of nothing

#     return calc_sum(n - 1) + n

# total = calc_sum(5)
# print(total)
