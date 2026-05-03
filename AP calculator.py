#GP calculator

a = int(input("enter the first term :"))
r = int(input("enter the common ratio :"))
n = int(input("enter the  no. of terms :"))
sum_infinite = a / (r - 1)
sum_finite = a*(1 - r^n)/(1 - r)
term = a*r^(n -1)
answer = input("enter what to find :")
if(answer == "sum_infinite"):
    print(sum_infinite)

if(answer == "sum_finite"):
    print(sum_finite)

if(answer == "term"):
    print(term)