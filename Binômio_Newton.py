#Binômio de Newton

def fatorial (n):
  fat = n
  while n > 1:
    n = n - 1
    fat = fat * n
  return fat


def binom (n, k):
 newton = fatorial (n) / (fatorial (k) * fatorial (n-k))
 return newton
  