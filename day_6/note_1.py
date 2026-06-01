'''
--------operator-------
operator : +, =
operand = a, b, 20

#1. Arithmetic operand
a = 5
 print(a+b) #addition
 print(a-b) #difference
 print(a*b) #multiply
 print(a/b) #divide
 print(a**b) #expinential
 print(a//b) #floor
 print(a % b) #modulus


 #2. comparision operator or relatvive operator: >,< <=, >=, ==
 a = 20
 b = 30
 print(a==b)

 #3. assignment operator : = +=,
 a = 20
 a = a+1
 print(a)

a = 20
a -= 1
print(a)

a %=2

#4. logical operator : and, or, not
a = 20
b = 30

print(a>12 and b>50)
print(a == 20 or a<12)
print(not b ==30)


#membership operator : in, not in
a = ("my name is rohan" in a)
a = [1, 2, 3, 4, 5]
print(2 not in a)

identity operator : is, is not
a=[1, 2, 3]
b=[1, 2, 3]

print(id(a))
print(id(b))
print(a is b)

print(a ==b)

is vs ==


----bitwise operator: &, |, ~  ---------
a = 12
b = 13

print(a | b)
print(~a)


-----------precendance----------------
1. ()
2. ** right to left
3. *, /, //, % : left tp right
comparision
and or not

'''