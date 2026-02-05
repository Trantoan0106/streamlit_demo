def fact(n:int)->int:
    n= int(n)
    result = 1
    for i in range(2,n+1):
        result *=i
    return result    