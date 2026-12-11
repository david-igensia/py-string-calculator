def add(numbers: str) -> int:
    if numbers == "":
        return 0
    return sum(int(part) for part in numbers.replace("\n", ",").split(","))