def fun(N, x):
  if x == 0:
    return 
  print(N)
  fun(N, x-1)

ans = fun(15,4)
