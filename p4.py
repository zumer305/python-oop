#  1. Indexing (List, Tuple, String)

my_list = [10, 20, 30]
my_tuple = (100, 200, 300)
my_string = "Hello"

print("List indexing:", my_list[0])      # 10
print("Tuple indexing:", my_tuple[1])    # 200
print("String indexing:", my_string[2])  # l


#  2. Order Preservation

# List (ordered)
lst = [3, 1, 2]
print("List order:", lst)

# Dictionary (ordered in Python 3.7+)
d = {"a": 1, "b": 2, "c": 3}
print("Dict order:", d)

# Set (unordered)
s = {3, 1, 2}
print("Set order (random):", s)


#  3. Mutability

# List (mutable)
lst2 = [1, 2, 3]
lst2[0] = 100
print("Mutable list:", lst2)

# Tuple (immutable)
t = (1, 2, 3)
# t[0] = 100   #  Error (cannot change)
print("Immutable tuple:", t)


#  4. Duplicates

# List (duplicates allowed)
dup_list = [1, 2, 2, 3]
print("List duplicates:", dup_list)

# Set (duplicates NOT allowed)
dup_set = {1, 2, 2, 3}
print("Set duplicates removed:", dup_set)