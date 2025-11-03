# class Restaurant:
#     def __init__(self, restaurant_name, cuisine_type):
#         self.restaurant_name = restaurant_name
#         self.cuisine_type = cuisine_type
#         self.number_served = 0
#
#
#     def describe_restaurant(self):
#         print("Restaurant Name:", self.restaurant_name)
#         print("Cuisine Type:", self.cuisine_type)
#         print("Number Served:", self.number_served)
#
#
#     def open_restaurant(self):
#         print(f'{self.restaurant_name}正在营业')
#
#
#     def set_number_served(self, number_served):
#         """修改人数"""
#         self.number_served = number_served
#
#
#     def increment_number_served(self, number_served):
#         self.number_served += number_served
#
#
# a = Restaurant('任绍洋', '包间')
# # a.set_number_served(23)
# a.increment_number_served(100)
# a.describe_restaurant()
# a.open_restaurant()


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


a = User('任', '绍洋', '18', '男')
a.describe_user()
a.greet_user()
a.increment_login_attempt()
a.increment_login_attempt()
a.reset_login_attempt()
