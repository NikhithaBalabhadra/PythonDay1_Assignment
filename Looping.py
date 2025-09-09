fruits=["apple","banana","cherry"]
for x in fruits:
    print(x)
for x in "banana":
    print(x,end='-')
print()

for x in range(1,6):
    print(x,end=' ')
print()

for x in range(1,6,2):
    print(x,end=' ')
else:
    print("Finally finished")
print()

adj=["red","big","tasty"]
fruits=["apple","banana","cherry"]
for x in adj:
    for y in fruits:
        print(x,y)