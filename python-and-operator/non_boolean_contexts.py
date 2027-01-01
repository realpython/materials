a_list = ["expected value", "other value"]

# Use a conditional statement
flag = False
if len(a_list) > 0 and a_list[0] == "expected value":
    flag = True
print(flag)

# Use an "and" expression
flag = False
flag = len(a_list) > 0 and a_list[0] == "expected value"
print(flag)
