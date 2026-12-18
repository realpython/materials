# Return a new list that is the result of
# adding element to the head (front) of input_list
def attach_head(element, input_list):
    return [element] + input_list


if __name__ == "__main__":
    print(
        attach_head(
            1, attach_head(46, attach_head(-31, attach_head("hello", [])))
        )
    )
