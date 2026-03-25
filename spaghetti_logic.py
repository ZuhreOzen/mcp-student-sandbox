from typing import Iterable, List


def calculate_total(value: float, rate: float = 1.15) -> float:
    """Return the applied total for a single numeric value."""
    return value * rate


def format_total(value: float) -> str:
    """Return a human-readable formatted total string."""
    return f"Total: {value:.2f}"


def append_log(values: List[float], path: str = "log.txt") -> None:
    """Append the list of calculated values to a log file."""
    with open(path, "a", encoding="utf-8") as f:
        f.write(str(values) + "\n")


def process_data(data: Iterable[float], rate: float = 1.15, log_path: str = "log.txt") -> List[float]:
    """Process numeric data by applying rate, printing output and logging results."""
    results: List[float] = []
    for item in data:
        total = calculate_total(item, rate)
        print(format_total(total))
        results.append(total)

    append_log(results, log_path)
    return results
