import glob
import sys
from collections import deque
for file in glob.glob('/input/*'):
    sys.stdout = open(file.replace('in', 'out'), 'w')
    for maze in open(file).read().split(' ')[1:]:
        width = int(maze.split()[0]) + 1
        dist = [-(cell in '.E') for cell in maze + '\n' * width]
        queue = deque([maze.find("S")])
        while queue:
            node = queue.popleft()
            for nxt in node + 1, node - 1, node - width, node + width:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[maze.find("E")])
