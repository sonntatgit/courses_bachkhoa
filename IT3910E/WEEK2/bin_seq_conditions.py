#Given an integer n, write a program that generates 
# all binary sequences without consecutive 11 in a lexicographic order.

n = int(input())

a = [0 for _ in range(n)]
def Try(k):
    if k == n:
        print("".join(str(x) for x in a))
    else:
        for i in range(2):
            if (k >= 1) and (a[k - 1] == i == 1):
                continue
            else:
                a[k] = i
            Try(k + 1)

Try(0)
