friends = ["apple","orange",5,354.06,False,"Akash","Rohan"]
print(friends[0])
friends.append("Harry")  #"append" means to add the item in the end
print(friends)

l1 = [1,4,7,543,0,2,5] 
l1.sort()     # we use ".sort" to sort the numbers in order
print(l1)
 
l1.reverse() #to reverse the string we use ".reverse"
print (l1)

l1.insert(3,3333)  #"inset"3333 such that its index in the list is 3
print(l1)

# l1.pop(3) #to delete the specific item "pop"
print(l1.pop(3))
print(l1)

l1.remove(2)    #used to "remove" specific item we dont give inndex we give actual item to be removed
 
print(l1)

friends.remove("orange")
print(friends)

friends.extend(["zabeen","mahi"])
print (friends)

a = [1, 2, 3]
a.clear()
print(a)  # [] remove all the elements from the list

a = [10, 20, 30]
print(a.index(20))  # 1 return the index

a = [1, 2, 3]
b = a.copy()
print(b)  # [1, 2, 3]

