#https://www.hackerrank.com/challenges/two-strings/problem

def twoStrings(s1, s2):
    # Write your code here
    '''
    for i in s1:
        if i in s2: 
            return 'YES'
    '''
    hash={}
    for i in s1:
        if i in hash:
            hash[i]+=1
        else:
            hash[i]=1
    for i in s2:
        if i in hash:
            return 'YES'
    
    return 'NO'
