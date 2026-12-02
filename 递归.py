'''
def fbn(n):
    if n == 1 or n == 2:
        return 1
    else:
        return fbn(n-1) + fbn(n-2)
print(fbn(7))
'''
'''
def peach(day):
    if day == 10:
        return 1
    else:
        return (peach(day + 1) + 1) * 2
print(peach(1))
'''
'''
def f(n):
    if n == 1:
        return 3
    else:
        return 2 * f(n-1) + 1
print(f(5))
'''

'''
def hanoi_tower(num, a, b, c):
    '''
    num:盘子的数量
    a:初始柱子
    b:辅助柱子
    c:目标柱子
    '''
    if num == 1:
        print(a, '-->', c)
    else:
        #移动上面所有的盘到B柱子，中间会借助C柱子
        hanoi_tower(num - 1, a, c, b)
        #移动最后一个盘到C柱子
        print(a, '-->', c)
        #把B柱子上的所有盘移动到C柱子上，借助A柱子
        hanoi_tower(num - 1, b, a, c)
hanoi_tower(4, 'A', 'B', 'C')
'''