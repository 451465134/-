def add(a, b):
    while a:
        a1 = a.pop()
        print(f'正在打印的模型:{a1}')
        b.append(a1)


# def subtract(b):
#     for b1 in b:
#         if b1 == '任绍洋':
#             print(f'\n以经打印好的模型:{b1}')
#         else:
#             print(f'以经打印好的模型:{b1}')
#     print(f'已经完成的模型{b}')
#
#
# a = ['朱书文', '彭泽林', '任绍洋']
# b = []
# add(a, b)
# subtract(b)
