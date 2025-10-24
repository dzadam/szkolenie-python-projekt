
# Wzorzec projektury - Rejestr
# Prosty kalkulator z dekoratorami rejestrującymi operacje

from typing import Callable, Dict, Tuple

OPERATIONS: Dict[str, Callable[[int, int], float]] = {}

def operation_register(nazwa):
    def decorator(func):
        
        if OPERATIONS.get(nazwa) is None:
            OPERATIONS[nazwa] = func

        def wrapper(*args, **kwargs):
            print(f"{nazwa}{func}")
            r = func(*args, **kwargs)
            return r
        return wrapper
    return decorator

@operation_register("+")
def add(a: int, b: int) -> int:
    """Zwróć sumę argumentów."""
    return a + b

@operation_register("-")
def sub(a: int, b: int) -> int:
    """Zwróć różnicę argumentów."""
    return a - b

@operation_register("*")
def mul(a: int, b: int) -> int:
    """Zwróć iloczyn argumentów."""
    return a * b

@operation_register("/")
def div(a: int, b: int) -> float:
    """Zwróć iloraz argumentów."""
    return a / b

@operation_register("**")
def pow(a: int, b: int) -> float:
    """Zwróć potęgę argumentów."""
    return a ** b


def get_data() -> Tuple[str, int, int]:
    """Pobierz dane od użytkownika, walidując znak operacji."""
    operation = input(f"Podaj rodzaj operacji ({','.join(oper for oper in OPERATIONS)}): ")

    if operation not in OPERATIONS:
        raise ValueError("Podano niepoprawny operator!")

    a = int(input("Podaj pierwszy argument: "))
    b = int(input("Podaj drugi argument: "))
    return operation, a, b


def main() -> None:
    """Zbierz dane, wykonaj działanie i pokaż wynik."""
    operation, a, b = get_data()
    result = OPERATIONS[operation](a, b)
    print(f"Wynik operacji {a}{operation}{b} = {result}")


if __name__ == "__main__":
    main()

operations = OPERATIONS

#print(OPERATIONS)