class MyFileReader:
    def __init__(self, file_path):
        self.__path = file_path
        self.__file_object = None

    def __enter__(self):
        self.__file_object = open(self.__path)
        return self

    def __exit__(self, exc_type, exc_value, exc_tb):
        self.__file_object.close()

    # Additional methods implemented below


if __name__ == "__main__":
    with MyFileReader("dog_breeds.txt") as reader:
        # Perform custom class operations
        pass
