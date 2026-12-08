t = int(input()) #test cases num

for _ in range(t):
    n = int(input()) #len of s
    s = input()
    count = 0
    
    for i in range(n):
        if s[i] != s[(i+1) % n]: #s[(i+1) % n] helps mainly to compare the 1st and last element 
            count += 1
        
    if count == n: #all elements are diff 
        print (n)
    else:
        print(count + 1)
