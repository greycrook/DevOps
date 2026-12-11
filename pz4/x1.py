def count_coins(path):
    with open(path, encoding="utf-8") as file:
        return sum(int(line.strip()) for line in file if line.strip())
