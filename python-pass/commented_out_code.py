import logging

logging.basicConfig(level=logging.INFO)


def expensive_computation(context, input_value):
    print(f"Computing {input_value!r} in {context!r}")


def process(context, input_value):
    if input_value is not None:
        # Temporarily commented out the expensive computation
        # expensive_computation(context, input_value)
        # Added pass to make code valid
        pass
    else:
        logging.info("skipping expensive: %s", input_value)


def write_to_file(fname, data):
    # Discard data for now
    # with open(fname, "w") as fpout:
    #     fpout.write(data)
    pass


if __name__ == "__main__":
    process("demo", 42)
    process("demo", None)
    write_to_file("results.dat", "some data")
