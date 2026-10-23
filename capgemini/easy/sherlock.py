#https://www.hackerrank.com/challenges/sherlock-and-valid-string/problem?isFullScreen=true

def isValid(s):
    # Write your code here
    dic={}
    for i in s:
        if i in dic:
            dic[i]+=1
        else:
            dic[i]=1
    val=[]
    for v in dic.values():
        val.append(v)
    val.sort()
    if val[0]==val[-1]:
        return 'YES'
    if val[0]==1 and val[-1]==val[1]:
        return 'YES'
    if val[0]==val[-2] and val[-1]==val[-2]+1:
        return 'YES'
    
    return 'NO'