def piggy_bank(start=0):
    balance = start
    while True:
        command = yield balance
        if command == "stop":
            return balance
        if command is None:
            continue
        if balance + command < 0:
            continue
        balance += command
