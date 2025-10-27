

def reverse(a, a_size, n):
    temp = 0

    while (temp<a_size):

        start = temp

        end = min(temp+n-1, a_size -1)

        while (start < end):

            a[start], a[end] = a[end], a[start]
            start += 1; end-=1

        temp += n

a = [5,10,10,5,23,32,1000,1,7,56,109,21]

n = 3
a_size = len(a)
reverse(a, a_size, n)