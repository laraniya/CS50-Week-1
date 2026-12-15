s = set()
s.add(1)
s.add(2)
s.add(3)
s.add(4)
s.add(3) #adding a duplicate will not show in the output
s.remove(2)
print(s)
print(f"the set has {len(s)} elements")
