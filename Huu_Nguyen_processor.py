# Huu Nguyen
# Course: CSC 4210/6210 Computer Architecture
# Task 1: Data Systems

# binary converter
def convert_to_binary(number):
    return format(number, "032b")
# hex converter
def convert_to_hex(number):
    return format(number, "08X")

def process_data(input_val, output_format):
    # signed 32 bit boundary
    MIN_INT32 = -2147483648
    MAX_INT32 = 2147483647

    overflow_flag = 0
    saturated_flag = 0

    try:
        x = int(input_val)
    except ValueError as e:
        raise ValueError("Must enter a valid decimal integer string.", e)

    if x > MAX_INT32:
        x = MAX_INT32
        overflow_flag = 1
        saturated_flag = 1
    elif x < MIN_INT32:
        x = MIN_INT32
        overflow_flag = 1
        saturated_flag = 1

    # cap the value to 32 bits
    internal_32bit = x & 0xFFFFFFFF

    output_format = output_format.upper()

    if output_format == "DEC":
        value_out = str(x)
    elif output_format == "BIN":
        value_out = f"{convert_to_binary(internal_32bit)}"
    elif output_format == "HEX":
        value_out = f"{convert_to_hex(internal_32bit)}"
    else:
        raise ValueError("Invalid output format. Must be DEC, BIN, or HEX.")

    return value_out, overflow_flag, saturated_flag


def run_tests():
    print("Running Task 1 Unit Tests...\n")

    test_cases = [
        {"desc": "1. Positive number", "val": "123"},
        {"desc": "2. Zero", "val": "0"},
        {"desc": "3. Negative number", "val": "-123"},
        {"desc": "4. Boundary value (MAX_INT32)", "val": "2147483647"},
        {"desc": "4. Boundary value (MIN_INT32)", "val": "-2147483648"},
        {"desc": "5. Overflow value (MAX_INT32 + 1)", "val": "2147483648"},
        {"desc": "5. Overflow value (MIN_INT32 - 1)", "val": "-2147483649"},
    ]

    formats = ["DEC", "BIN", "HEX"]

    for cases in test_cases:
        print(f"--- {cases['desc']} (Input: {cases['val']}) ---")
        for fmt in formats:
            val_out, ovf, sat = process_data(cases["val"], fmt)
            print(
                f"Format: {fmt} | Output: {val_out:32} | Overflow: {ovf} | Saturated: {sat}"
            )
        print()


if __name__ == "__main__":
    run_tests()
