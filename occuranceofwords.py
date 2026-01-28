line="abcdewrabcwrexcerecdefsfcde"
n=len(line)
ans=[]
for i in range(n):
    count = 1
    for j in range(i+1, n):
        if line[i] == line[j]:
            count += 1
        else:
             continue
    ans.append([line[i], count])
print(ans)
