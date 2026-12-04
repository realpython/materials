class PngReader:
    # Every .png file contains this in the header. Use it to verify
    # the file is indeed a .png.
    _expected_magic = b"\x89PNG\r\n\x1a\n"

    def __init__(self, file_path):
        # Ensure the file has the right extension
        if not file_path.endswith(".png"):
            raise ValueError("File must have a '.png' extension")
        self.__path = file_path
        self.__file_object = None

    def __enter__(self):
        self.__file_object = open(self.__path, "rb")

        magic = self.__file_object.read(8)
        if magic != self._expected_magic:
            raise ValueError("The file is not a properly formatted .png file!")

        return self

    def __exit__(self, exc_type, exc_value, exc_tb):
        self.__file_object.close()

    def __iter__(self):
        # This and __next__() are used to create a custom iterator
        return self

    def __next__(self):
        # Read the file in "chunks", the building blocks of a PNG
        initial_data = self.__file_object.read(4)

        # The file has reached EOF. This means we can't go any further,
        # so stop the iteration by raising StopIteration.
        if initial_data == b"":
            raise StopIteration
        else:
            # Each chunk has a len, type, data (based on len) and crc
            # Grab these values and return them as a tuple
            chunk_len = int.from_bytes(initial_data, byteorder="big")
            chunk_type = self.__file_object.read(4)
            chunk_data = self.__file_object.read(chunk_len)
            chunk_crc = self.__file_object.read(4)
            return chunk_len, chunk_type, chunk_data, chunk_crc
