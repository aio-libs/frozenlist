"""Measure common FrozenList operations with both available implementations."""

from timeit import Timer

from frozenlist import FrozenList, PyFrozenList


def main() -> None:
    implementations = [("python", PyFrozenList)]
    if FrozenList is not PyFrozenList:
        implementations.append(("extension", FrozenList))

    for name, implementation in implementations:
        print(f"\n{name}")
        for size in (0, 16, 1024):
            values = list(range(size))
            frozen = implementation(values)
            frozen.freeze()
            operations = {
                "construct": lambda: implementation(values),
                "iterate": lambda: tuple(frozen),
                "construct and freeze": lambda: implementation(values).freeze(),
                "hash": lambda: hash(frozen),
            }
            for operation, run in operations.items():
                number = 1_000
                duration = min(Timer(run).repeat(repeat=5, number=number))
                print(f"{size:>4}  {operation:<20} {duration / number * 1e6:8.3f} us")


if __name__ == "__main__":
    main()
