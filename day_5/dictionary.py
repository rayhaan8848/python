'''
---------Dictionary---------
collectoin of data items(data structure) that key-value pair,whcich is
mutable, order(v-3.7), donotallow duplicate

a ={
"name" : "rohan",
"age" : "99",
"address" : "home"
}

a = dict(name="rohan", age=99)
print(len(a))
print(a)
print(type(a))


----------a.get_is mostly used in program------------
print(a["name])
print(a.get("age", "data is not found"))
print(a.key())
print(a.value())
print(a.items())


----------new------
a={
   "age":100,
   "email": "rohan@gmail.com"
}
b = {
    "age":99,
    "email": "rayhaan@gamil.com"
}
a.update(b)

a.pop("name")
a.popitem()
del a["name"]
print(a)





'''
# a ={
# "name" : "rohan",
# "age" : "99",
# "address" : "home"
# }
# #a.clear()
# #a.setdefault("address", "lele")
# b=["ram", "syam", "rohan", "sujan"]

# c=dict.fromkeys(b, "present")
# c["rohan"]="absent"
# print(c)


'''
# Nested dictionary

# a = {
# "names":["sujan", "ram", "hari"],
# "ages": [22, 33, 44]
# }
# print(a["name"][1])
# '''
# a = {
# "names":["sujan", "ram", "hari"],
# "ages": [22, 33, 44]
# }
# print(a["names"][1])

'''
a={
"roll no 1" : {
"name" : "sujan",
"age": 10
},
"roll no 2":{
"name":"hari "
"age":77
}
}
a["roll no 2"]['name']="hari bahadur"
'''




