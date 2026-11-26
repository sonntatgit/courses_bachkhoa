n, w = map(int, input().split())
array = list(map(int, input().split()))
count = 0


sub_sum = sum(array[0 : w])
if not (sub_sum & 1):
     count += 1

for i in range(w, n):
    sub_sum = sub_sum + array[i] - array[i - w]
    if not ((sub_sum) & 1):
        count += 1

print(count)
