t = int(input())

for i in range(t):
    s = input()

    if len(s)%2 == 0 and  s[:len(s)//2] == s[len(s)//2:]:  #a single / gives decimal number but index ain't in decimal
        print("YES")
    else:
        print("NO")
