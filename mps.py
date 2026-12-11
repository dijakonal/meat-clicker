import slint


def mps_loop(mps):
    while True:

        components = slint.load_file("app.slint")
        window = components.MainWindow()

        # Read properties
        print(window.counter)    # Output: 0
        print(window.user_name)  # Output: Guest (note the hyphen -> underscore)

        # Write properties (updates the UI automatically)
        window.counter = 10
        window.user_name = "Alice"