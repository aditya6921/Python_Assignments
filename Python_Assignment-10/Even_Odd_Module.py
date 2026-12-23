def Even_Odd(N):
    even = list()
    odd = list()
    for i in range(N+1):
        if(i % 2 == 0):
            even.append(i)
        else:
            odd.append(i)
    return even,odd