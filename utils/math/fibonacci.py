from typing import Callable


# create funct for fibonacci calculation with caching
def caching_fibonacci() -> Callable[[int], int]:
    cache = {}
    def fibonacci(n: int) -> int:
        if n <= 0:
            return 0
        elif n == 1:
            return 1
        elif n in cache:
            return cache[n]
        else: 
            cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
            return cache[n]
    return fibonacci


def main():
    func_fibonacci = caching_fibonacci()
    while True:
        n = input("Calculate fibonacci for entered number (or 'q' to exit): ")
        if n.lower() == "q":
            break
        try:
            n = int(n)
            if n >= 999:
                print("Please enter a number less than 999 to avoid long computation times.")
                continue

            print(f"fibonacci({n}) = {func_fibonacci(n)}")
        except ValueError:
            print("Please enter a valid integer.") 


if __name__ == "__main__":
    main()