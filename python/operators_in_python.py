# Operators in Python

#Define a string
x = "Hello"
print (x)

#Concatenate strings
print (x + ", my name is Andy") 

#boolean condition returns true or false
print ("Hello" in x) 
print ("Andy" in x)  # The value of x did not change.

#Change a string
print (x.upper())  #upper case
print (x.lower())  #lower case

#change a string value
x = x + ", welcome to python"
print (x)

# Split a string
print (x.split())

print() #print an empty line


#String slicing
print (x[0]) #first character
print (x[1]) #second character
print (x[-1]) #last character
print (x[-2]) #second to last character
print (x[0:5]) #first 5 not including [5]
print (x[2:]) # third character onwards not including second
print (x[:]) # All

print ()

#Mathematical operators
a=20
b=25
c=5

print(a+b) #add two numbers
print(a-b) #subtract two numbers
print(b*a) #multiply two numbers
print(b/a) #divide two numbers

a = a+1 #add 1 to a
print(a)
a += 1 #add 1 to a, alternative way
print(a)
a -= 1 #subtract 1 from a
print(a)
a *= 2 #multiply a by 2
print(a)
a /= 3 #divide a by 3
print(a)

print (c**2) #square of c

# Square root needs the 'math' library
import math
print (math.sqrt(9))

