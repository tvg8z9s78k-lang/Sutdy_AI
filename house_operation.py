from my_tools import *
houses = [] # 房屋信息列表
house_id = 0 # 房屋编号
def main_menu():
    print("房屋出租系统菜单".center(32, '='))
    print("1. 新 增 房 源 信 息")
    print("2. 查 找 房 源 信 息")
    print("3. 删 除 房 源 信 息")
    print("4. 修 改 房 源 信 息")
    print("5. 显 示 房 源 信 息")
    print("6. 退   出   系   统")



def list_houses():
    print("房屋信息列表".center(32, '='))
    if houses:
        print("编号\t\t房主\t\t电话\t\t地址\t\t月租\t\t状态")
        for h in houses:
            print(f"{h['id']}\t\t{h['name']}\t\t{h['phone']}\t\t{h['address']}\t\t{h['rent']}\t\t{h['status']}")
        print("房屋信息显示完毕！".center(32, '='))


def add_house():
    print("新增房屋信息: ".center(32, '='))
    print("请输入房屋信息: ")
    name = input("房主: ")
    phone = input("电话: ")
    address = input("地址: ")
    rent = int(input("月租: "))
    status = input("状态: ")
    global house_id
    house_id += 1
    house = {"id": house_id,
            "name": name,
            "phone": phone,
            "address": address,
            "rent": rent,
            "status": status}
    houses.append(house)
    print("房屋信息添加成功！".center(32, '='))

def del_house():
    print("删除房屋信息: ".center(32, '='))
    del_id = int(input("请输入要删除的房屋编号(输入-1取消): "))
    if del_id == -1:
        print("你取消了删除操作！".center(32, '='))
        return
    
    choice = choice_input()

    
    if choice == 'y':
        house = find_house_id(del_id)
        if house:
            houses.remove(house)
            print("房屋信息删除成功！".center(32, '='))
        else:
            print("未找到该房屋信息！".center(32, '='))
    else:
        print("你取消了删除操作！".center(32, '='))
    return

def find_house():
    print("查找房屋信息: ".center(32, '='))
    find_id = int(input("请输入要查找的房屋编号(输入-1取消): "))
    if find_id == -1:
        print("你取消了查找操作！".center(32, '='))
        return
    house = find_house_id(find_id)
    if house:
        print("编号\t\t房主\t\t电话\t\t地址\t\t月租\t\t状态")
        print(f"{house['id']}\t\t{house['name']}\t\t{house['phone']}\t\t{house['address']}\t\t{house['rent']}\t\t{house['status']}")
        print("房屋信息显示完毕！".center(32, '='))
    else:
        print("未找到该房屋信息！".center(32, '='))

def update():
    print("修改房屋信息: ".center(32, '='))
    update_id = int(input("请输入要修改的房屋编号(输入-1取消): "))
    if update_id == -1:
        print("你取消了修改操作！".center(32, '='))
        return
    house = find_house_id(update_id)
    if house:
        print("请输入新的房屋信息(按回车键跳过不修改): ")
        name = read_str(f"房主({house['name']}): ", house['name'])
        phone = read_str(f"电话({house['phone']}): ", house['phone'])
        address = read_str(f"地址({house['address']}): ", house['address'])
        rent = int(read_str(f"月租({house['rent']}): ", house['rent']))
        status = read_str(f"状态({house['status']}): ", house['status'])


def exit_sys():
    choice = choice_input()
    if choice == 'y':
        print("程序已退出。".center(32, '='))
        exit()
    else:
        print("你取消了退出操作！".center(32, '='))
        return
 
def find_house_id(find_id):
    for h in houses:
        if h['id'] == find_id:
            return h
    return None

