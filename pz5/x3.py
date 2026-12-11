def longest_run(path: str) -> tuple[int, int]:
    current_length = 0
    current_start = 0
    best_length = 0
    best_start = 0

    with open(path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            value = line.strip()

            if not value or value.startswith("#"):
                continue

            if value == "BLOOM":
                if current_length == 0:
                    current_start = line_number
                current_length += 1
            elif value == "STOP":
                if current_length > best_length:
                    best_length = current_length
                    best_start = current_start
                current_length = 0
                current_start = 0
            else:
                raise ValueError(f"строка {line_number}")

    if current_length > best_length:
        best_length = current_length
        best_start = current_start

    return best_length, best_start
