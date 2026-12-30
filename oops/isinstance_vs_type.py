class Employee:
    pass


class Developer(Employee):
    pass


class BackendDeveloper(Employee):
    pass


obj = BackendDeveloper()

print(isinstance(obj, Employee))  # True
print(isinstance(obj, Developer))  # False
print(isinstance(obj, BackendDeveloper))  # True
print(isinstance(obj, object))  # true since all the python class is of parent object type

print(type(obj) is Employee)  # False
print(type(obj) is Developer)  # False
print(type(obj) is BackendDeveloper)  # True
print(issubclass(BackendDeveloper, Employee))  # True

for cls in BackendDeveloper.mro():
    print(cls.__name__)
