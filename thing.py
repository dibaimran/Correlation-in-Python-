from scipy.special import gamma, spence
import math



def inner(i, j):
    a = gamma((5*j+i) / 3) * 5**(-(5*j+i) / 3) * 5**i
    b = gamma(1 + (j-i) / 3)**2 * gamma(1 + i) * gamma(1 + j)
    print(a, b, a/b)
    return a / b

s = 0

for i in range(1, 86):
    for j in range(1, 86):
        s += inner(i, j)

right = math.log(5) - s

print(right)

z = (1 + math.sqrt(5)) / 2 * math.e**(math.pi*1j/5)
left = 5 / math.pi * spence(1-z)

print(left)
