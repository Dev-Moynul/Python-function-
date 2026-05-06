import sys
input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n = int(input())
    a = input().strip()
    b = input().strip()
    
    total_open = a.count('(') + b.count('(')
    
    if total_open != n:
        print("NO")
        continue
    
    prefix_open = 0
    possible = True
    
    for i in range(n):
        if a[i] == '(':
            prefix_open += 1
        if b[i] == '(':
            prefix_open += 1
        
        if prefix_open < 2 * ((i + 2) // 2):
            possible = False
            break
    
    print("YES" if possible else "NO")