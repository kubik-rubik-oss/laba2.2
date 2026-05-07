class UserData:
    def __init__(self, name, age):
        self.user_name = name
        self.age = age

    def print_info(self):
        print(f"User: {self.user_name}, Age: {self.age}")


def process_data(datalist):
    result = []

    for d in datalist:
        if d.age > 18:
            result.append(d.user_name.upper())

    return result