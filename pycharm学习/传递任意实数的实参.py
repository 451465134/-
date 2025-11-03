# def a1(*a2):
#     print(f'您点的三明治加入的食材有{a2}')
#
#
# a1(1, 2, 3)


def a1(a2, a3, **a):
    a['制造商'] = a2
    a['型号'] = a3
    return a


a = a1(a2='rsy', a3='zsu',
   a4=1, b=3)
print(a)