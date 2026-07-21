n=int(input("enter a number"))
def fact(n):
 if n==1 or n==0:
  return 1
 else:
  return n*(n-1)
print("the fact of number is:",fact(n))
