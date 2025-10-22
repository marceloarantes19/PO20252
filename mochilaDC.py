def geraMochilas(ia, atu, x, m):
  if ia == len(x):
    m.append(atu)
  else:
    esq = atu[:]
    dir = atu[:]
    dir[ia] = 1
    geraMochilas(ia+1, esq, x, m)
    geraMochilas(ia+1, dir, x, m)

p = [4,6,3,2]
v = [5,7,9,6]
x = [0,0,0,0]
C = 12
mochilas = []
geraMochilas(0, x, x, mochilas)
mm, mv, mp = [], 0, 0
for i in mochilas:
  peso = 0
  valor = 0
  for j in range(0,len(i)):
    #rint(p[j], i[j])
    peso  = peso  + (p[j] if i[j] == 1 else 0)
    valor = valor + (v[j] if i[j] == 1 else 0)
  print(i, peso, valor)
  if peso <= C and valor > mv:
    mm, mv, mp = i, valor, peso 

print("mochila: ", mm, mv, mp)