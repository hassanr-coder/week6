'''
Rayaan Hassan
CMSC 111
Spring 2026
Week 6 Assignment 2
'''
tuple1= ('joe','kim','ted','mark','sam')

try:
    print(tuple1)
    
    print(tuple1[0])

    print('sam' in tuple1)
    print('jessy' in tuple1)

    tuple1.add('jessy')

except Exception as e:
    print("Some Error Happened", e)