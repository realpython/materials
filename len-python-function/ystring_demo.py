from ystring import YString

message = YString("Real Python? Yes! Start reading today to learn Python")
print(message)
print(len(message))  # Returns number of Ys in message

first_test = "tomorrow"
second_test = "today"

print(bool(first_test))
print(bool(YString(first_test)))
print(bool(second_test))
print(bool(YString(second_test)))
