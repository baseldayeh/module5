#!/usr/bin/env python3

Original_list = [2, 8, 9, 48, 8, 22, -12, 2]

New_list = set()

i = 0
while i < len(Original_list):
    if Original_list[i]>5:
        New_list.add(Original_list[i] + 2)

    i += 1

print(Original_list)
print(New_list)
