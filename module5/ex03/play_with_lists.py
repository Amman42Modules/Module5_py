#!/usr/bin/env python3

original = [2, 8, 9, 48, 8, 22, -12, 2]
newl = []

for i in range(len(original)):
    if original[i] > 5:
        newl = newl + [(original[i]+2)]

print ("Original list: ", original)
print("New list: ", set(newl))
