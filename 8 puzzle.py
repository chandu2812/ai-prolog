from collections import deque
goal = "123456780"
def nbr(s):
    i = s.index("0")
    r = []
    for d in [-3, 3, -1, 1]:
        j = i + d
        if 0 <= j < 9 and not (i%3==0 and d==-1) and not (i%3==2 and d==1):
            t = list(s)
            t[i], t[j] = t[j], t[i]
            r.append("".join(t))
    return r
start = input("Start: ")
q = deque([start])
p = {start: None}
while q:
    s = q.popleft()
    if s == goal: break
    for n in nbr(s):
        if n not in p:
            p[n] = s
            q.append(n)
path = []
t = goal
while t:
    path.append(t)
    t = p[t]
path.reverse()
for x in path:
    print(x)