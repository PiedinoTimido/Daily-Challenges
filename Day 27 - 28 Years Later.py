from collections import deque #<----- CHEAT MODE ENABLE!
#again we are dividing this in phases

def days_to_infect(grid):
    #1: SETUP
    rows = len(grid)
    cols = len(grid[0])
    queue = deque()
    healthy_count = 0

    #2: SCANNING THE GRID
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '🧟':
                queue.append((r, c, 0))
            elif grid[r][c] == '👤':
                healthy_count += 1
    if healthy_count == 0:
        return 0

    days_passed = 0
    #3: INFECTION
    while queue:
        r, c, d = queue.popleft()
        days_passed = d #update the day

        #check all 4 adjacent directions (Up, Down, Left, Right)
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            #if within bounds we find a healthy human (poor guy)
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '👤':
                grid[nr][nc] = '🧟' #infected! poor guy :(
                healthy_count -= 1
                queue.append((nr, nc, d + 1))

    return days_passed if healthy_count == 0 else -1 #and return to me

print(days_to_infect([
  ['👤', ' ', ' ', '🧟'],
  [' ', '👤', '👤', ' '],
  [' ', '👤', ' ', '👤'],
  ['👤', '👤', '👤', ' ']
]))