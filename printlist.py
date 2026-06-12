def print_list(idx,list):
    if idx==len(list):
        return
    print(list[idx])
    print_list(idx+1,list)
fruits = ["apple","banana","litchi","mango"]
print_list(0,fruits)
# def print_list(idx, items):
#     if idx == len(items):
#         return
#     print(items[idx])
#     print_list(idx + 1, items)

# fruits = ["apple", "banana", "litchi", "mango"]
# print_list(0, fruits)
