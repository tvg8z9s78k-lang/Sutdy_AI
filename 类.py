'''
class A01:
    def max(self, list):
        return max(list)
print(A01().max([1.1, 2.9, -1.9, 67.9]))
'''
'''
class Book:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def update_price(self):
        if self.price > 150:
            self.price = 150
        elif self.price > 100:
            self.price = 100
        else:
            self.price = self.price
    def info(self):
        print(f"书的信息{self.name}{self.price}")


book = Book("天龙八部", 200)
book.info()
book.update_price()
book.info()
'''
'''
import math
class Circle:
    def __init__(self, r):
        self.r = r

    def len(self):
        len = 2 * math.pi * self.r
        print(f"该圆的周长为{round(len, 2)}")
    def area(self):
        area = math.pi * self.r**2
        print(f"圆的面积为{round(area, 2)}")
c = Circle(6)
c.len()
'''
'''
class Cal:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def sum(self):
        return self.num1 + self.num2
    def minus(self):
        return self.num1 - self.num2
    def mul(self):
        return self.num1 * self.num2
    def div(self):
        if self.num2 == 0:
            print("除数不能为0！")
            return None
        else:
            return self.num1 / self.num2
'''

# class Music:
#     def __init__(self, name, times):
#         self.name = name
#         self.times = times

#     def play(self):
#         print(f"音乐{self.name}正在播放中，时长{self.times}")

#     def get_info(self):
#         return f"音乐信息为name：{self.name}，times：{self.times}"

# A = Music("AAA", "6分20秒")
# A.play()



# import random
# print("局数\t\tTom\tComputer\tResult")


# class Tom:
    
    
#     def __init__(self):
#         self.a = None
#         self.round = 0

#     def play_round(self,a):
#         comp = random.randint(0,3)
#         self.a = a 
#         self.round += 1
#         if self.a == 0 and comp == 0:
#             print(f"{self.round}\t\t{self.a}\t\t{comp}\t\ttie")
#         elif self.a == 0 and comp == 1:
#             print(f"{self.round}\t\t{self.a}\t\t{comp}\t\twin")
#         elif self.a == 0 and comp== 2:
#             print(f"{self.round}\t\t{self.a}\t\t{comp}\t\tlose")
#         elif self.a == 1 and comp == 0:
#             print(f"{self.round}\t\t{self.a}\t\t{comp}\t\tlose")
#         elif self.a == 1 and comp == 1:
#             print(f"{self.round}\t\t{self.a}\t\t{comp}\t\ttie")
#         elif self.a == 1 and comp == 2:
#             print(f"{self.round}\t\t{self.a}\t\t{comp}\t\twin")
#         elif self.a == 2 and comp == 0:
#             print(f"{self.round}\t\t{self.a}\t\t{comp}\t\twin")
#         elif self.a == 2 and comp == 1:
#             print(f"{self.round}\t\t{self.a}\t\t{comp}\t\tlose")
#         elif self.a == 2 and comp == 2:
#             print(f"{self.round}\t\t{self.a}\t\t{comp}\t\ttie")

# tom = Tom()
# tom.play_round(1)
# tom.play_round(2)
# tom.play_round(3)
# tom.play_round(4)
# tom.play_round(5)