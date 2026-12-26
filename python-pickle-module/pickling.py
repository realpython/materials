import pickle


class ExampleClass:
    def __init__(self):
        self.a_number = 35
        self.a_string = "hey"
        self.a_list = [1, 2, 3]
        self.a_dict = {"first": "a", "second": 2, "third": [1, 2, 3]}
        self.a_tuple = (22, 23)


my_object = ExampleClass()

my_pickled_object = pickle.dumps(my_object)  # Pickle the object
print(f"This is my pickled object:\n{my_pickled_object}\n")

my_object.a_dict = None

my_unpickled_object = pickle.loads(my_pickled_object)  # Unpickle it
print(f"a_dict of the unpickled object:\n{my_unpickled_object.a_dict}")
