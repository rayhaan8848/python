# Task 1: Remove All Vowels from a String
# Objective
# Write a Python program that takes a string from the user and removes all vowel letters (a, e, i,
# o, u) from it. The program should handle both uppercase and lowercase vowels.

# text = input("Please Enter the Text")
# b=text.lower()
# print(b.replace("a", " ").replace("e", " ").replace("i", " ").replace("o", " ").replace("u", " "))

# Question number 2 ----check palindrome is not

# text = input("Enter the word:-").lower()

# user_text = (text.replace(" ", ""))
# print(user_text == user_text[: : -1])

#Question number 3
'''Write a Python program that contains a predefined paragraph string. Take a word as user
input and count how many times that word appears in the paragraph (case-insensitive).
Display the count.'''

# text = ("The quick brown fox jumps over the lazy dog. The dog was not that lazy, really.").lower()
# word = input("Enter the word:- ")
# print(text.count(word))

'''q.4 couunt he vowels letters'''

# text = input("Enter the word").lower()
# print(text.count('a')+text.count('e')+text.count('i')+text.count('o')+text.count('u'))



'''Q.5 Given a string containing parentheses ( ) with dynamic content inside them, write a program
that removes both the parentheses and the text enclosed within them, regardless of length or
position.'''

# input=("helloarb (nepal) world")
# a = input[:6]
# b= (input[-5:])
# print(a + b)

# input = ("hello (nepal) world")
# start = input.index("(")
# end = input.index(")")
# print(input[:start-1]+input[end+1:])

'''
q.6 Write a program that stores a username and a password. The program should display the
username as it is, but mask the password by replacing every character with an asterisk (*) of
the same length.
'''
# a = input("Enter the UserName")
# b = input("Enter the password")
# p = len(b)
# c = p*"*"
# print(f"pass:-{a} \n password:- {c}")

'''
Q.7 Write a program that takes a sentence and replaces a specific word with another word. For
example, replace the word "bad" with "good" in the given text.
'''
# word = input("Enter the text")
# print(word.replace('good', 'bad'))

'''
q.8 Write a program that takes a raw username and cleans it according to the following rules:
remove leading and trailing spaces, remove all dot (.) characters, and convert the result to
lowercase.
'''
# input = ("   Rohan.   ").lower()
# print(input.replace('.', '').replace(' ', ''))

'''q.9 Write a program that takes a username and a domain, and combines them into a properly
formatted email address.'''

# username = input("Enter your user name: ")
# domain = input("Enter your domain: ")
# print(f"{username}@{domain}")

'''Q.10 Write a program that takes a password and checks the following properties: whether it is
alphanumeric, whether it is entirely lowercase, and whether it is entirely uppercase. Display a
clear result for each check.'''
 
text = input("Enter your pass")
print("alpha", text.isalpha())
print("num", text.isalnum())
print("lowercase", text.islower())




