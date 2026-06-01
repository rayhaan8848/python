'''Write a Python program that takes a sentence as input from the user, 
then counts and displays
the number of words in the sentence.'''

# name = input("what is your Name:")
# b = name.split(" ")
# print(len(b))

# '''Write a Python program that takes a sentence as input and produces a new string with the words
# in reverse order, while keeping each word in its original form.'''

# text = ("Hello World! Python is awesome")
# text_split=text.split()
# final=(text_split[::-1])
# text_rev=" ".join(final)
# print(text_rev)



'''Q:3 Write a Python program that takes a list of numbers and prints the second largest number from
the list.'''

# number = [4, 5, 1, 4, 2, 3, 8, 9, 11, 55, 0, 9]
# large = sorted(number)
# print(large[-2]) 

'''
Q. 4Write a Python program that takes a list and swaps its first and last elements.
'''

# q.5 Write a Python program that takes a sentence as input from the user, then finds and displays the
# longest word in the sentence.
 
# word = ("Learning Python is really enjoyable")
# list_word=word.split()
# ok=(max(list_word, key=len))
# result= f"logest word: {ok} ,{len(ok)} characters"
# print(result)

'''
Q.6 Given a list, rotate its elements to the left by 2 positions and print the result. You must not use
any for or while loop.
'''
# data = [1, 2, 3, 4]
# k = 2
# start = data[-k:]
# again = data[:-k]
# print(start+again)




'''Given a list of single-character strings, produce a new list where each string is converted to
uppercase.'''

# a =  ['a', 'b', 'c', 'd']
# b = [a[0].upper(),a[1].upper(),a[2].upper(),a[3].upper()]
# print(b)

# Task 10: Marks Calculator
# Given a list of marks, calculate and display the following:
# marks = [85, 92, 78, 90, 88]
# total = sum(marks)
# count = len(marks)
# average = total/count
# print(f'{total} marks,{count}of marks,{average} average marks')


'''Q.9 '''
task =[]
task.append("wakeup")
task.append("Brush")
task.append("Breakfast")
print(f'all tasks {task}')

remove = task.pop()
print(remove)

task[0] = task[0] + " [DONE]"
'''confused to mark done from 1st task'''
print(task)

task.clear()
print("\nall task cleared")

# Given a list that contains both numbers and inner lists, build a new list that contains only the
# elements from the inner (nested) lists.

# a = [1, 2, [3, 4], 5, [6, 7], 8]
# b = a[2]
# c = a[4]
# print(b+c)








