def choice_input():
    print("请输入你的选择(Y/N): ", end="")
    while True:
        choice = input()
        if choice.lower() == 'y' or choice.lower() == 'n':
            break
        else:
            print("输入无效，请重新输入(Y/N): ", end="")
    return choice.lower()

def read_str(tip, default):
    str = input(tip)
    if len(str) > 0:
        return str
    else:
        return default

