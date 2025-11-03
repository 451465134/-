class User:
    def __init__(self, 名, 姓, 年龄, 性别):
        self.性别 = 性别
        self.名 = 名
        self.姓 = 姓
        self.年龄 = 年龄
        self.笔的数量 = 0

    def describe_user(self):
        print(f'姓名:{self.姓}{self.名}')
        print(f'姓别:{self.性别}')
        print(f'年龄:{self.年龄}')
        print(f'笔的数量:{self.笔的数量}\n')

    def greet_user(self):
        print(f'{self.姓}{self.名}您好')

    def increment_login_attempt(self):
        self.笔的数量 += 1
        print('-------------修改后------------------')
        print(f'笔的数量:{self.笔的数量}\n')

    def reset_login_attempt(self):
        self.笔的数量 = 0
        print('-------------归零后--------')
        print(f'笔的数量:{self.笔的数量}\n')


class Privileges:
    def __init__(self):
        self.privileges = ['can add post', 'can delete post', 'can ban user']

    def show_privileges(self):
        print(f'管理员权限{self.privileges}')


class Admin(User):
    def __init__(self, 名, 姓, 年龄, 性别):
        super().__init__(名, 姓, 年龄, 性别)
        self.privileges = Privileges()


a = Admin('绍洋', '任', '18', '男')
a.privileges.show_privileges()

