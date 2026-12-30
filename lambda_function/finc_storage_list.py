"""
storing lambda in the list
"""

func_list = []

for i in range(5):
    func_list.append(lambda: i)


print([f() for f in func_list])