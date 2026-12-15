import os, bisect
a = os.listdir('/input')[0]
d = map(int, open('/input/'+a).read().split())
out = open('/output/'+a[:-2]+'out','w')
for i in range(next(d)):
  a = []
  for i in range(next(d)):
    n = next(d)
    i = bisect.bisect(a, n - 1)
    a[i:i + 1] = n,
  print(len(a), file=out)