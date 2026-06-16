n = int(input("Enter a number: "))

def linear(n):
    if (n == 0):
        return
    print(n,end = " ")
    linear(n-1)

print("Linear Reccurion: ")
linear(n)

def tail(n):
    if (n==0):
        return
    print(n,end=" ")
    tail(n-1)

print("\nTail Reccursion:")
tail(n)

def head(n):
    if (n==0):
        return
    head(n-1)
    print(n,end=" ")

print("\nHead Reccursion:")
head(n)

def inc_dec(n):
    if (n==0):
        return
    print(n,end=" ")
    inc_dec(n-1)
    print(n,end=" ")

print("\nIncreasing - Decreasing:")
inc_dec(n)

def tree(n):
    if (n==0):
        return
    print(n,end=" ")
    tree(n-1)
    tree(n-1)

print("\nTree Recurrsion:")
tree(n)