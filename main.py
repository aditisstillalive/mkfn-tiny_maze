import glob
import sys
from collections import Counter, defaultdict, deque
for file in glob.glob('/input/*'):
    sys.stdout = open(file.replace('in', 'out'), 'w')
    for line in open(file).read().split(' ')[1:]:
        n = int(line.split()[0]) + 1
        dist = [-(value in '.E') for value in line + '\n' * n]
        queue = deque([line.find("S")])
        while queue:
            node = queue.popleft()
            for nxt in node + 1, node - 1, node - n, node + n:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[line.find("E")])
