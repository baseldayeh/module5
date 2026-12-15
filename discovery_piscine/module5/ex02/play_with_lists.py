#!/usr/bin/env python3

Original_list = [2, 8, 9, 48, 8, 22, -12, 2]

i=0
New_list =[]
while  i < 8:
    if Original_list[i] > 5:
        New_list.append(Original_list[i]+2)

    i+=1


print(f"original list : {Original_list}")
print(f"original list : {New_list}") 
