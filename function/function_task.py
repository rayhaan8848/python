# Write a Python function that takes a list of integers as input and returns 
# a new list with the elements sorted in descending order, 
# but with all odd numbers appearing before all even numbers


# def num(a):   
#     even = []
#     odd = []
#     for i in a:
#         if i%2==0:
#             even.append(i)
#         else:
#             odd.append(i)
#     even.sort(reverse=True)
#     odd.sort(reverse=True)
#     c = odd+even
#     return c
# e = [1,2,3,4,5,6,7,8,9]
# x=num(e)
# print(x)



# nums = [1,2,3,4,5,6,7]


# def rev_num(nums):
#     even = list(filter(lambda x:x%2==0,nums))
#     even.sort(reverse=True)
#     odd = list(filter(lambda x:x%2 !=0, nums))
#     odd.sort(reverse=True)
#     print(odd+even)
# x = rev_num([1,2,3,4,5,6,7,8,9,10])

'''
Extract Lengths of Strings
Use map() to get the lengths of strings in a list.
words = ["apple", "banana", "cherry", "date"]
Output: [5, 6, 6, 4]
'''

# words = ["apple", "banana", "cherry", "date"]
# a = list(map(len, words))
# print(a)


'''Filter Palindromic Words
Use filter() to extract words that are palindromes (same forwards and backwards).
words = ["madam", "racecar", "python", "level", "hello"]'''

# words= ["madam", "racecar", "python", "level", "hello"]
# def show(i):
#      i == i[::-1]
# b = list(filter(show, words))
# print(b)
# words= ["madam", "racecar", "python", "level", "hello"]
# print(list(filter(lambda words: words==words[::-1], words)))

# '''Task 1: Filter Names Starting with 'A'
# Use filter() to get names that start with the letter 'A' (case-insensitive).
# names = ["Alice", "bob", "Anna", "David", "alex"]'''

# names = ["Alice", "bob", "Anna", "David", "alex"]
# print(list(filter(lambda names:names.lower().startswith("a"), names)))

# '''
# Write a Python function that takes two lists of integers as input and returns 
# a new list containing only the numbers that are present in both lists,
# but with each number appearing only once in the final list.'''
# def show(num_1, num_2):
#     a = set(num_1)
#     b = set(num_2)
#     c=a.intersection(b)
#     print(list(c))
# show([1,2,4,6,7,4,8], [1,3,4,5,6,8])
'''Write a Python program to extract only the domain names 
from a list of URLs and store them in a new list
input=['www.google.com', 'www.youtube.com', 'github.com', 'www.facebook.com', 'openai.com']
output=["google","youtube","github","facebook","openai"]'''

urls=['www.google.com', 'www.youtube.com', 'github.com', 'www.facebook.com', 'openai.com']
domain = []
for i in urls:
    name = i.replace("www.", " " ).split(".")[0]
    domain.append(name)
print(domain)

