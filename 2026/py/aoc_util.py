def format_input(in_path : str, callback : callable) -> ...:
    with open(in_path) as f:
        input_str: str = f.read()

    return callback(input_str)