cowboy = {"age": 32, "horse": "mustang", "hat_size": "large"}

if "name" in cowboy:
    name = cowboy["name"]
else:
    name = "The Man with No Name"
print(repr(name))

name = cowboy.get("name", "The Man with No Name")
print(repr(name))

if "name" not in cowboy:
    cowboy["name"] = "The Man with No Name"
name = cowboy["name"]
print(repr(name))

cowboy = {"age": 32, "horse": "mustang", "hat_size": "large"}
name = cowboy.setdefault("name", "The Man with No Name")
print(repr(name))
print(cowboy)
