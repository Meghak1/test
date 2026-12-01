
def func(count): 
  if count == 4:
    return
  count+=1
  func(count)
  print("meg")

ans = func(0)
