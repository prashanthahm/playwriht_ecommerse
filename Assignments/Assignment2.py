#1 Find the factorial of number

num =int(input('Enter number'))
fact=1
for i in range(1,num+1):
    fact=fact*i
print("factorial of", num, "is", fact)


#2 Count the occurrence of Characters in a string
string =input("Enter a string")
for i in string:
    count =string.count(i)
    print(i, ":", count)


#3 Remove duplicates from a list
l=[10,11,30,40,22,12,11,35,35,40,12]
l2=list(set(l))
print("original:" , l)
print("list after  removing duplicate:" ,l2)