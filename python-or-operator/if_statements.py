def answer():
    ans = input("Do you...? (yes/no): ")
    if ans.lower() == "yes" or ans.lower() == "y":
        print(f"Positive answer: {ans}")
    elif ans.lower() == "no" or ans.lower() == "n":
        print(f"Negative answer: {ans}")


def my_range(x):
    if x < 20 or x > 40:
        print("Outside")
    else:
        print("Inside")


if __name__ == "__main__":
    answer()
    my_range(25)
    my_range(18)
