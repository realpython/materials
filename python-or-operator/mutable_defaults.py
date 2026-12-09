# A mutable default argument retains state between calls
def mutable_default(lst=[]):  # Try to use a mutable value as default
    lst.append(1)  # Change same object each time
    print(lst)


mutable_default(lst=[3, 2])  # Default not used
mutable_default()  # Default used
mutable_default()  # Default grows on each call
mutable_default()


# The traditional (and safest) solution
def mutable_default(lst=None):  # Use None as formal default
    if lst is None:
        lst = []  # Default used? Then lst gets a new empty list.
    lst.append(1)
    print(lst)


mutable_default(lst=[3, 2])  # Default not used
mutable_default()  # Default used
mutable_default()


# Almost the same, using the or operator
def mutable_default(lst=None):  # Use None as formal default
    lst = lst or []  # Default used? Then lst gets an empty list.
    lst.append(1)
    print(lst)


mutable_default(lst=[3, 2])  # Default not used
mutable_default()  # Default used
mutable_default()
