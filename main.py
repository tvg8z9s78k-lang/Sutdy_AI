from house_operation import *


def main():
    while True:
        main_menu()
        choice = int(input("请输入你的选择(1-6): "))
        match choice:
            case 1:
                add_house()
                continue
            case 2:
                find_house()
            case 3:
                del_house()
            case 4:
                pass
            case 5:
                list_houses()
            case 6:
                exit_sys()
            case _:
                print("输入无效，请重新输入(1-6): ", end="")


#测试
if __name__ == "__main__":
    main()
    print("程序已退出。")