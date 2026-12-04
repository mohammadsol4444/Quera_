text = input().strip()

while True:
    command = input().strip().split()
    if not command:
        continue
    
    if command[0] == "EXIT":
        break
    elif command[0] == "PRINT":
        print(text)
    elif command[0] == "SHIFT-R":
        n = int(command[1])
        if text:
            n = n % len(text)
            text = text[-n:] + text[:-n]
    elif command[0] == "SHIFT-L":
        n = int(command[1])
        if text:
            n = n % len(text)
            text = text[n:] + text[:n]
    elif command[0] == "EXTEND":
        n = int(command[1])
        text += '*' * n
    elif command[0] == "SHRINK":
        n = int(command[1])
        text = text[:-n] if n <= len(text) else ''
    elif command[0] == "REVERSE":
        text = text[::-1]
    elif command[0] == "PUT":
        i = int(command[1]) - 1
        c = command[2]
        if 0 <= i < len(text):
            text = text[:i] + c + text[i+1:]
