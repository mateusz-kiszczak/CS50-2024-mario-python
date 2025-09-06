from cs50 import get_int


while True:
    try:
        # Get user prompt
        height = get_int("Height: ")

        if height > 0 and height < 9:
            # Create mario hashes blocks
            for i in range(0, height):
                print(f'{" " * (height - (i + 1))}{"#" * (i + 1)}  {"#" * (i + 1)}')
            break
    except ValueError:
        print("Wrong input!")
