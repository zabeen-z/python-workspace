marks = {
    "Harry": 95,
    "zabeen":100,
    "Rohan":39
}
print(marks.items())  #print all the items in the dictionary
print(marks.keys())   #print all the keys like (['harry','zabeen','Rohan'])

#"Harry"=keys
#95 = values

print(marks.values())

marks.update({"Harry":93})
print(marks)

print(marks.get("zabeen2")) #100  ✨#prints none  #DIFFERENCE B/W print("marks.get("zabeen2")) and 
                                  # print (marks["zabeen2"])✨
# print(marks["zabeen2"]) #print "ERROR"

marks.clear()  #to delete all the methods in dictionary
print(marks) 

d = {}
print(type(d))

print(type(marks))
