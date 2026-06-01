# #qustion 1
# text=input("please enter the text")
# print(text.replace("a", " ").replace('e', '').replace('i', ' ').replace('o', ' ').replace('u', ' '))

#question 2

# text=input("Please Enter a Palindrome word")
# print(text == text[: : -1])

#question number three 3

# para= '''the quick brown fox jumps over the lazy dog. the dog was not th
# at lazy, really'''
# par = input("Enter the word")
# print(para.lower().count(par))

#question number 4

# word=input("Enter the the word: ")
# print(word.lower(),word.count("a")+word.count('e')+word.count('i')+word.count('o')+word.count('u'))

# question number 5

# a = input("Enter the text:- hello (nepal) world")
# print(a.replace("(nepal)", " "))
# a ="hello (nepal) world"
# start= (a.index("("))
# print(start)
# end = (a.index(")"))
# print(end)
# print(a[:start-1]+a[end+1:])




# #question number 6
# username = input("Enter user name:-")
# password = input(" Enter the Password:- ")
# print(username)
# # print(password.replace("8848", "********"))
# b = len(password)
# print(b*"*")

#question number 7
# text =input("enter the text")
# print(text.replace("bad", "good"))

#qustion number 8
# text = input("Enter the Word:- ")
# text = text.strip().replace(".", "").lower()
# print(text)

#Question number 9
# name = input("Enter your Name:-")
# domain = input("Enter your Domain:-")
# print(name + "@" + domain)

#Question Number 10
# enter_password = input("Enter your password")
# print("alphanumeric:" , enter_password.isalnum())
# print("lowercase:",enter_password.islower())
# print("uppercase :",enter_password.isupper())

#question number 11
# email = input("Enter your email") #rohan@gmail.com
# print(email[0:5:1])

#question number 12

text = input("type anything")
print(text.replace(" ", "_"))
