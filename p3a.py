class MyList:
    def __init__(self):
        self._data = []   # internal list

    #  Append method (only integers allowed)
    def append(self, value):
        if isinstance(value, int):
            self._data.append(value)
        else:
            print("Only integers are allowed!")

    #  Remove method
    def remove(self, value):
        if value in self._data:
            self._data.remove(value)
        else:
            print("Value not found!")

    #  Length support (len())
    def __len__(self):
        return len(self._data)

    #  Indexing support (obj[index])
    def __getitem__(self, index):
        return self._data[index]

    #  String representation (print)
    def __str__(self):
        return str(self._data)
    


lst = MyList()

lst.append(10)
lst.append(20)
lst.append("hello")   #  reject

print(lst)            # [10, 20]

print(len(lst))       # 2

print(lst[0])         # 10

lst.remove(10)
print(lst)            # [20]