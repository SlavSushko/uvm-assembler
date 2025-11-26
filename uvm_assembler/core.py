from pathlib import Path
from typing import List, Dict,Any
import yaml

class UVMAssembler:
    def __init__(self):
        self.program: List[Dict[str, Any]] = []

    def load_file(self, path: str) -> List[Dict]:
        path = Path(path)
        if not path.exists():
            raise FileNotFoundError(f"Файл не найден: {path}")

        with path.open('r', encoding='utf-8') as f:
            data = yaml.safe_load(f)

        code = data.get('code', [])
        if not isinstance(code, list):
            raise ValueError("В файле .uasm должно быть поле 'code' — список команд")

        self.program.clear()
        for i, item in enumerate(code):
            if not isinstance(item, dict) or len(item) != 1:
                raise ValueError(f"Команда {i}: ожидался формат {{мнемоника: {{аргументы}}}}")
            self._assemble(item)

        return self.program

    def _assemble(self, instr: dict):
        (mnemonic, args), = instr.items()

        if mnemonic == "load":
            dst = int(args["dst"])
            val = int(args["value"])
            self.program.append({
                "type": "load",
                "fields": (0, dst & 0x7FFFFFF, val & 0xFFFF)
            })
        elif mnemonic == "read":
            self.program.append({
                "type": "read",
                "fields": (
                    7,
                    int(args["offset"]) & 0x3FF,
                    int(args["src_addr"]) & 0x7FFFFFF,
                    int(args["dst"]) & 0x7FFFFFF
                )
            })
        elif mnemonic == "write":
            self.program.append({
                "type": "write",
                "fields": (
                    1,
                    int(args["src"]) & 0x7FFFFFF,
                    int(args["base_addr"]) & 0x7FFFFFF,
                    int(args["offset"]) & 0x3FF
                )
            })
        elif mnemonic == "sgn":
            self.program.append({
                "type": "sgn",
                "fields": (
                    2,
                    int(args["src"]) & 0x7FFFFFF,
                    int(args["dst_addr"]) & 0x7FFFFFF
                )
            })
        else:
            raise ValueError(f"Неизвестная команда: {mnemonic}")

    def to_bytes(self) -> bytes:
        out = bytearray()
        for instr in self.program:
            fields = instr["fields"]
            if instr["type"] in ("load", "sgn"):
                a, b, c = fields
                val = (a & 0x7) | (b << 3) | (c << 30)
            elif instr["type"] == "read":
                a, b, c, d = fields
                val = (a & 0x7) | (b << 3) | (c << 13) | (d << 40)
            elif instr["type"] == "write":
                a, b, c, d = fields
                val = (a & 0x7) | (b << 3) | (c << 30) | (d << 57)
            out.extend(val.to_bytes(11, "little"))
        return bytes(out)