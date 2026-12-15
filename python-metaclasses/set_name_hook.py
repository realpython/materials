class Field:
    def __set_name__(self, owner, name):
        self.name = name


class Model:
    title = Field()
    author = Field()


print((Model.title.name, Model.author.name))
