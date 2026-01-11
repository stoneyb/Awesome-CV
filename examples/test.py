import math

def getMinimumUniqueSum(arr):
    totals = []
    for rng in arr:
        a_min, a_max = rng.split(' ')
        maxsqrt = int(math.sqrt(float(a_max)))
        print maxsqrt, a_min, a_max
        total = 0
        print maxsqrt ** 2
        print a_min
        print (maxsqrt ** 2) >= a_min
        while(maxsqrt ** 2 >= int(a_min)):
            maxsqrt -= 1
            total += 1
        totals.append(total)
    return totals

print getMinimumUniqueSum(["3 9"])
