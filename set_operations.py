'''
Rayaan Hassan
CMSC 111
Spring 2026
Week 6 Assignment 3
'''
def add_element_to_set(set_to_update, element_to_add):
    set_to_update.add(element_to_add)
    return set_to_update

set1 ={90210, 22093, 90211, 22094, 90212, 22095} 
try:
    print(set1)

    set2= add_element_to_set(set1, "22096")
    print(set2)

    print("22095" in set1)

    set2.remove(90210)
    set2.remove(22093)
    set2.remove(90211)

    print(set2)

    print(set1.union(set2))


except:
    print("Some Error Happened")