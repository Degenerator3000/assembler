import sys
import csv

COMMANDS = {
    "load": {"fields": ["B", "C"], "size": 6},
    "read": {"fields": ["B", "C"], "size": 3},
    "write": {"fields": ["B", "C", "D"], "size": 4},
    "sgn": {"fields": ["B", "C", "D"], "size": 4},
}


def parse_csv(input_file):
    intermediate = []
    with open(input_file, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            if not row:
                continue
            opcode = row[0].strip().lower()
            if opcode not in COMMANDS:
                raise ValueError(f"Неизвестная команда: {opcode}")
            fields = COMMANDS[opcode]["fields"]
            if len(row) - 1 != len(fields):
                raise ValueError(f"Неверное количество аргументов для {opcode}: {row}")
            args = [int(arg.strip()) for arg in row[1:]]
            cmd = {"opcode": opcode, "args": args}
            intermediate.append(cmd)
    return intermediate


def print_intermediate(intermediate):
    for i, cmd in enumerate(intermediate):
        print(f"Команда {i}: {cmd['opcode'].upper()}")
        fields = COMMANDS[cmd["opcode"]]["fields"]
        for field, value in zip(fields, cmd["args"]):
            print(f"  {field}: {value}")
        print()


def main():
    if len(sys.argv) < 4:
        print("Использование: python assembler.py <input.csv> <output.bin> --test")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]
    test_mode = len(sys.argv) > 3 and sys.argv[3] == "--test"

    try:
        intermediate = parse_csv(input_file)

        if test_mode:
            print_intermediate(intermediate)
        import json
        with open(output_file + ".json", "w") as f:
            json.dump(intermediate, f, indent=2)

        print(f"Обработано команд: {len(intermediate)}")

    except Exception as e:
        print(f"Ошибка: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()