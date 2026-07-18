s= {1,34,68,987,"zabeen"}

print(s,type(s))

s.add(566)
print(s,type(s))

s.update([564,98765])
print(s)

s.remove(1)
print(s)

s.discard (5) #if there is no 5 in the set it doesnot return error
print(s)

print (s.pop()) #pop random element
print(s)

d = {1,2,3}
d.clear() #clear all the elements in the set
print(d)

#union combaine two sets
a={14,26}
b={38,45}
print(a.union(b))
#intersection
a = {1, 2}
b = {2, 3}
print(a.intersection(b))   # {2}
#difference
a = {1, 2, 3}
b = {2, 3}
print(a.difference(b))   # {1}
