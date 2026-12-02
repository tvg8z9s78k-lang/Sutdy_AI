from abc import ABC, abstractmethod
import json

class Book:
    def __init__(self, book_id, title, author, total_num):
        self.book_id = book_id          #书籍编号
        self.title = title              #书籍标题
        self.author = author            #书籍作者
        self.total_num = total_num      #数据总数
        self.__available_num = total_num  #可借数量

    def borrow_book(self): #借阅书籍
        if self.__available_num > 0:
            self.__available_num -= 1
            return True
        return False

    def return_book(self): #归还书籍
        if self.__available_num < self.total_num:
            self.__available_num += 1
            return True
        return False

    def get_available_num(self): #获取可借数量
        return self.__available_num



class Member(ABC):
    def __init__(self, member_id, name, password):
        self.member_id = member_id      #会员编号
        self.name = name                #会员姓名
        self.__password = password      #会员密码
        self.__borrowed_books = []      #已借书籍列表

    def borrow_book(self, book:Book): #判断是否已到最大借阅书籍数量
         if len(self.__borrowed_books) >= self.get_max_books():
            print("已达到最大借书数量，无法借阅更多书籍。")
            return False

         if book.borrow_book(): #判断书籍是否可借
             self.__borrowed_books.append(book)
             print(f"{self.name} 成功借阅了《{book.title}》。") 
             return True
         else:
            print(f"借阅《{book.title}》失败，书籍已借完。")
            return False

    def return_book(self, book:Book): #归还书籍
        if book not in self.__borrowed_books:
            print(f"{self.name} 没有借阅《{book.title}》，无法归还。")
            return False
        if book.return_book():
            self.__borrowed_books.remove(book)
            print(f"{self.name} 成功归还了《{book.title}》。")
            return True

    def get_borrowed_books(self): #获取已借书籍列表
        return self.__borrowed_books

    def get_password(self): #获取会员密码
        return self.__password
    
    @abstractmethod
    def get_max_books(self) -> int: #获取最大借书数量
        pass

class NormalMember(Member):
    def get_max_books(self) -> int:
            return 3

class VIPMember(Member):
    def __init__(self, member_id, name, password, vip_level):
            super().__init__(member_id, name, password)
            self.vip_level = vip_level  # VIP等级
    def get_max_books(self) -> int:
        return 6 + self.vip_level  # VIP会员最大借书数量为6本加上VIP等级

class LibrarySystem:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.current_member: Member | None = None
        self.load_books_data()
        self.load_members_data()

    def load_books_data(self):
        with open("C:/work/books.json", "r", encoding="utf-8") as f:
            books_data = json.load(f)
            for book in books_data:
                self.books[book['编号']] = Book(book['编号'], book['标题'], book['作者'], book['数量'])
            print("书籍数据加载完成。")
    def load_members_data(self):
        with open("C:/work/members.json", "r", encoding="utf-8") as f:
            members_data = json.load(f)
            for member in members_data:
                if member['卡号'].startswith('N'):
                    self.members[member['卡号']] = NormalMember(member['卡号'], member['姓名'], member['密码'])
                elif member['卡号'].startswith('V'):
                    self.members[member['卡号']] = VIPMember(member['卡号'], member['姓名'], member['密码'], member['会员等级'])
            print("会员数据加载完成。")

    def login(self):
        while True:
            print("欢迎使用图书管理系统，请登录。")
            member_id = input("请输入会员卡号：")
            password = input("请输入密码：")

            if member_id not in self.members:
                print("会员卡号不存在，请重新输入。")
                continue

            member = self.members[member_id]
            if member.get_password() == password:
                print("登录成功。")
                self.current_member = member
                return True
            else:
                print("密码错误，请重新输入。")
                continue

    def borrow_book(self): #借阅书籍
        for book in self.books.values():
            print(f"编号: {book.book_id}, 标题: {book.title}, 作者: {book.author}, 总数: {book.total_num}, 可借数量: {book.get_available_num()}")
        book_id = input("请输入要借阅的书籍编号：")
        if book_id not in self.books:
            print("书籍编号不存在，请重新输入。")
            return
        else:
            self.current_member.borrow_book(self.books[book_id])

    def return_book(self): #归还书籍
        borrowed_books = self.current_member.get_borrowed_books()
        print("您已借阅的书籍如下：")
        for book in borrowed_books:
            print(f"编号: {book.book_id}, 标题: {book.title}, 作者: {book.author}")
        book_id = input("请输入要归还的书籍编号：")
        if book_id not in self.books:
            print("书籍编号不存在，请重新输入。")
            return
        self.current_member.return_book(self.books[book_id])

    def view_borrowed_books(self): #查看已借书籍
        borrowed_books = self.current_member.get_borrowed_books()
        if len(borrowed_books) > 0:
            print("您已借阅的书籍如下：")
            for book in borrowed_books:
                print(f"编号: {book.book_id}, 标题: {book.title}, 作者: {book.author}")
        else:
            print("您尚未借阅任何书籍。")


    def run(self):
        if self.login():
            while True:
                print()
                print("1. 借阅书籍")
                print("2. 归还书籍")
                print("3. 查看已借书籍")
                print("4. 退出系统")
                choice = input("请输入操作编号(1-4)：")
                match choice:
                    case "1":
                        self.borrow_book()
                    case "2":
                        self.return_book()
                    case "3":
                        self.view_borrowed_books()
                    case "4":
                        print("退出系统。")
                        break
                    case _:
                        print("无效的操作编号，请重新输入。")




if __name__ == "__main__":
    ls = LibrarySystem()
    ls.run()