class MyDict:
    def __init__(self):
        self._data = {}   # internal dictionary

    #  Set key-value pair (only string keys allowed)
    def __setitem__(self, key, value):
        if isinstance(key, str):
            self._data[key] = value
        else:
            print("Only string keys are allowed!")

    #  Get value using key
    def __getitem__(self, key):
        if key in self._data:
            return self._data[key]
        else:
            print("Key not found!")

    #  Delete key
    def __delitem__(self, key):
        if key in self._data:
            del self._data[key]
        else:
            print("Key not found!")

    #  Length support
    def __len__(self):
        return len(self._data)

    #  String representation
    def __str__(self):
        return str(self._data)
    


d = MyDict()

d["name"] = "Ali"
d["age"] = 21
d[123] = "invalid"   #  not allowed

print(d)             # {'name': 'Ali', 'age': 21}

print(d["name"])     # Ali

del d["age"]
print(d)             # {'name': 'Ali'}

print(len(d))        # 1