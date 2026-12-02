# age = 0
# while True:
#     try:
#         age = int(input("请输入你的年龄(请输入整数): "))
#     except Exception as e:
#         print("输入错误，请输入整数！")
#     else:
#         break
# print(f"你的年龄是: {age}")


class AgeError(Exception):
    pass

while True:
    try:
        age = int(input("请输入你的年龄(18-120): "))
        if not(18 <= age <= 120):
            raise AgeError("年龄必须在18到120之间! ")
    except ValueError:
        print("输入错误，请输入整数！")
    except AgeError as e:
        print(e)
    else:
        break
print(f"你的年龄是: {age}")
