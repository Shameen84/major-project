n=int(input("Enter the value of n:"))


def natural(n):
    print(n)
    if n==0:
        return
    return natural(n-1)

    natural(10)
