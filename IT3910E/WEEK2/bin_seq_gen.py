#Given an integer n, write a program that generates all the binary sequences of length n in a lexicographic order.

n = int(input())

a = [0 for _ in range(n)]
def Try(k):
    if k == n:
        print("".join(str(x) for x in a))
    else:
        for i in range(2):
            a[k] = i
            Try(k + 1)

Try(0)
