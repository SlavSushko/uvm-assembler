# uvm_assembler/cli.py
import argparse
from pathlib import Path
from .core import UVMAssembler

def print_instr(i: int, instr: dict):
    tp = instr["type"]
    f = instr["fields"]
    if tp in ("load", "sgn"):
        print(f"[{i}] {tp:<8} A={f[0]}, B={f[1]}, C={f[2]}")
    elif tp == "read":
        print(f"[{i}] {tp:<8} A={f[0]}, B={f[1]}, C={f[2]}, D={f[3]}")
    elif tp == "write":
        print(f"[{i}] {tp:<8} A={f[0]}, B={f[1]}, C={f[2]}, D={f[3]}")

def main():
    parser = argparse.ArgumentParser(
        description="УВМ Ассемблер"
    )
    parser.add_argument("input", help="Путь к файлу .uasm")
    parser.add_argument("output", nargs="?", help="Выходной .bin (не обязателен в --test)")
    parser.add_argument("--test", action="store_true", help="Режим тестирования")

    args = parser.parse_args()

    asm = UVMAssembler()
    try:
        program = asm.load_file(args.input)
    except Exception as e:
        print(f"Ошибка: {e}")
        return

    if args.test or args.output is None:
        print("=== Поля команд (A, B, C, D) ===")
        for i, instr in enumerate(program):
            print_instr(i, instr)

        print("\n=== Байтовое представление ===")
        data = asm.to_bytes()
        print(' '.join(f"0x{b:02X}," for b in data).rstrip(','))
    else:
        Path(args.output).write_bytes(asm.to_bytes())
        print(f"Собрано {len(program)} команд → {args.output}")

if __name__ == "__main__":
    main()