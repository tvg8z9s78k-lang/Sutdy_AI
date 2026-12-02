class Account:
        __name = None
        __balance = None
        __pwd = None


        def set_name(self, name):
            name = input("请输入您的名字: ")
            if 2 <= len(name) <= 4:
                self.__name = name
            else:
                print("名字长度请在2-4之间！！")


        def set_balance(self, balance):
            if balance > 20:
                self.__balance = balance
            else:
                print("输入余额不得小于20！！")


        def set_pwd(self, pwd):
            pwd = input("请输入您的密码: ")
            if len(pwd) == 6:
                self.__pwd = pwd
            else:
                print("密码不得少于6位！！")


        def query_info(self, name, pwd):
            if name == self.__name and pwd == self.__pwd:
                return f"账号信息{self.__name}  {self.__balance}"
            else:
                return "请输入正确的姓名密码！！"


account = Account()
account.set_name("zwy")
account.set_balance(10000)
account.set_pwd("123456")
print(account.query_info("zwy", "123456"))