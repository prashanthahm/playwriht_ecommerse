#write a program using ternary operator get the lowest value as an o/p


z1 = 100
z2 = 100
z3 = 600

z4 = z1 if z1 <= z2 and z1 <= z3 else z2 if z2 <= z3 else z3
print(z4)

print('----------------')

# 01 find the smallest of three number

n1 = int(input("Enter the 1st number: "))
n2 = int(input("Enter the 2st number: "))
n3 = int(input("Enter the 3st number: "))

if n1 < n2 and n1 < n3:
    print('1st number is the smallest')
elif n2 < n1 and n2 < n3:
    print('2nd number is the smallest' )
else:
    print('3rd number is the smallest')

    print("--------------")

#02 check whether a number is positive, negative or zero
number=int(input('enter a number:'))
if number > 0:
    print('number is a positive')
elif number < 0:
    print('number is negative')
else:
    print('number is zero')

    print("------------------")

#03 check whether number is even or odd
num=int(input("enter a number: "))
if num % 2 ==0:
    print("even number")
else :
    print("odd number")

#04 find the largest of two number
n1=int(input('enter 1st number: '))
n2=int(input('enter 2nd number: '))
if n1>n2:
    print('1st number is greater than 2nd number')
elif n2>n1:
    print('2nd number is grater than 1st number')
else:
    print('both are equal')


#05 find the largest of three number
n1=int(input('enter 1st number:'))
n2=int(input('enter 2nd number'))
n3=int(input('enter 3rd number:'))
if n1>n2 and n1>n3:
    print('fist number is largest')
elif n2>n1 and n2>n3:
    print('second number is largest')
else:
    print('third number is largest')

#06 check whether a person is eligible to vote
age=int(input('Enter your age'))
if age >18:
    print('eligible to vote')
else:
    print('not eligible to vote')


#07 check whether a number is divisible by 5 and 11
num=int(input('Enter number'))
if num%5==0 and num%11==0:
    print('number is divisible by 5 and 11')
else:
    print('number is not divisible by 5 and 11')


#08 check whether a number is a multiple of 3
num=int(input('Enter the number'))
if num%3==0:
    print('number is multiple of 3')
else:
    print('number is not multiple of 3')

