import abc
import enum

print(type(enum.Enum))
print(type(abc.ABC))
print((issubclass(enum.EnumType, type), issubclass(abc.ABCMeta, type)))
