def geraMochila(x, p, v, C):
  a, pa, va = x[:], 0, 0
  for i in range(0, len(x)):
    if pa + p[i] <= C:
      a[i] = 1
      pa = pa + p[i] 
      va = va + v[i]
  return a, pa, va
  
p = [4,6,3,2]
v = [5,7,9,6]
x = [0,0,0,0]
C = 12
mochilas = []
print("Mochila: ", geraMochila(x, p, v, C))
