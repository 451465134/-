class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        print("Restaurant Name:", self.restaurant_name)
        print("Cuisine Type:", self.cuisine_type)
        print("Number Served:", self.number_served)

    def open_restaurant(self):
        print(f'\n{self.restaurant_name}正在营业')

    def set_number_served(self, number_served):
        """修改人数"""
        self.number_served = number_served

    def increment_number_served(self, number_served):
        self.number_served += number_served


class IceCreamer(Restaurant):
    def __init__(self, restaurant_name, cuisine_type):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = []

    def add_flavor(self, *flavor):
        flavors = []
        for flavors in flavor:
            self.flavors.append(flavors)
        print(f'已添加的口味{self.flavors}')

    def remove_flavor(self):
        """"显示所有口味"""
        while self.flavors != []:
            a = self.flavors.pop()
            print(f'口味：{a}')


a = IceCreamer('RSY', '3号包间')
a.add_flavor('巧可力', '抹茶', '香草', '柠蒙', '可可')
a.remove_flavor()
a.describe_restaurant()
a.open_restaurant()
