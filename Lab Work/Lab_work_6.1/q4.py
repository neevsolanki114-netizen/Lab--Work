num=int(input("Enter the number you want "))

numberlist=[]

for i in range(num):

    num=int(input("enter the number {i+1}:"))

    numberlist.append(num)

print(sorted(numberlist))

print(sorted(numberlist,reverse=True))

print(numberlist[::-1])