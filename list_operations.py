'''
Rayaan Hassan
CMSC 111
Spring 2026
Week 6 Assignment 1
'''
def extend_my_list(list_to_extend, extend_number):
    for i in range (extend_number):
        
        i += 6
        list_to_extend.append(i)
    return list_to_extend
# List Created
list1 = [1, 2, 3, 4, 5]

try:
    print(extend_my_list(list1, 5))

    list1.remove(7)

    print(list1)

    list2 = list1[2:6]

    print(list2)

except:
    print("Some Error Happened")
    