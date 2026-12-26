def announce(function):
    """Prints a line when a function is defined, then gives the same function back."""
    print(f"Defining the {function.__name__} function")
    return function


@announce
def greet(name: str) -> str:
    """Returns a short greeting."""
    return f"Hello, {name}!"


print(greet("Sarah"))
