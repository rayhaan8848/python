#task---->1 
# Generate a list of squares of numbers from 1 to 10.
# a = []
# for i in range(1, 11):
#     a.append(i ** 2)
# print(a)

#now solving using list comprehesnion
#
# a = [i**2 for i in  range (1, 11) ]
# print(a)

#Convert all names in the list ["ram", "hari", "sita", "gita"] to uppercase.

# a = ["ram", "hari", "sita", "gita"]
# upper = []
# for name in a:
    
#     upper.append(name.upper())
# print(upper)

#now solving using list comprehesnion for q-2
# a = ["ram", "hari", "sita", "gita"]
# a = [name.upper() for name in a]
# print(a)


# Find the length of each word in ["apple", "cat", "elephant", "dog"].
# name =["apple", "cat", "elephant", "dog"]
# count = []
# for i in name:
#     count.append(len(i))
# print(count)

# name =["apple", "cat", "elephant", "dog"]
# b = [len(i) for i in name]
# print(b)


# Extract the first character of every word from ["python", "django", "flask", "fastapi"].
# a = ["python", "django", "flask", "fastapi"]
# b = [i[0] for i in a]
# print(b)

#Section B: Filtering Data

#From ["Ram","Sujan", "Hari", "Bibek", "Sita", "Anisha"], keep only names longer than 4 characters.

# names = ["Ram","Sujan", "Hari", "Bibek", "Sita", "Anisha"]
# a = []
# for i in names:
#     if len(i)>4:
#         a.append(i)
# print(a)

# names = ["Ram","Sujan", "Hari", "Bibek", "Sita", "Anisha"]
# a = [i for i in names if len(i)>4 ]
# print(a)

# Remove all negative numbers from [-5, 3, -1, 8, -9, 0, 4, -2, 7].

# a = [-5, 3, -1, 8, -9, 0, 4, -2, 7]

# b = []

# for i in a:
#     if i >= 0:
#         b.append(i)

# print(b)




# nums = [-5, 3, -1, 8, -9, 0, 4, -2, 7]

# result = [i for i in nums if i >= 0]

# print(result)

#Create a list of all numbers from 1 to 100 that are divisible by both 3 and 5.
# result = []

# a = [x for x in range(1, 101) if x % 15 == 0]
# print(a)



# Convert the list of numeric strings ["1", "2", "3", "4", "5"] into integers.

# a = ["1", "2", "3", "4", "5"]
# b = []
# for i in a:
#    b.append(int(i))
# print(b)

# a = ["1", "2", "3", "4", "5"]
# b = [int(i) for i in a]
# print(b)


#Given prices [1200, 400, 6000, 850, 3500] (NPR, excl. VAT), generate a list of VAT amounts at 13%.

# prices = [1200, 400, 6000, 850, 3500]
# vat = []
# for i in prices:
#     vat.append(i*0.13)
# print(vat)

# prices = [1200, 400, 6000, 850, 3500]
# vat = [i*0.13 for i in prices]
# print(vat)


#Section-D
#Flatten the nested list [[1, 2], [3, 4], [5, 6], [7, 8]] into a single flat list.
# a = [[1, 2], [3, 4], [5, 6], [7, 8]]
# b = [j for i in a for j in i]
# print(b)

# b = [ j for i in a for j in i]
# print(b)

# for i in a:
#     for j in i:
#         print(j)

#From the string "education", extract all vowels in the order they appear.

# a = "education"
# b = [i for i in a if i in 'aeiou']
# print(b)



# Q13
# Given marks [50, 45, 90, 60, 32, 78, 29, 55], create a list showing '<mark>=Pass' (if mark >= 45) or
# '<mark>=Fail' otherwise.
