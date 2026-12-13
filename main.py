import glob
import sys
from collections import Counter, defaultdict, deque
f, = glob.glob('/input/*')
sys.stdout = open(f.replace('in', 'out'), 'w')
for s in open(f).read().split(' ')[1:]:
        w = int(s.split()[0]) + 1
        s += ' ' * w
        dist = [-(c in '.E') for c in s]
        queue = deque([s.find('S')])
        while queue:
            node = queue.popleft()
            for nxt in node + 1, node - 1, node - w, node + w:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[s.find('E')])
