# УВМ Ассемблер — Этап 1

Ассемблер для учебной виртуальной машины (УВМ) с нестандартной битовой раскладкой команд.

## Поддерживаемые команды

| Мнемоника | Opcode | Описание                                    | Поля                  |
|----------|--------|---------------------------------------------|------------------------|
| `load`   | 0      | Загрузка константы в память                 | `dst`, `value`         |
| `write`  | 1      | Запись значения по косвенному адресу        | `src`, `base_addr`, `offset` |
| `sgn`    | 2      | Унарная операция sgn(x)                     | `src`, `dst_addr`      |
| `read`   | 7      | Чтение по адресу + смещение                 | `offset`, `src_addr`, `dst` |

## Формат файла `.uasm`

Используется YAML:

```yaml
name: my_program
code:
  - load:  { dst: 100, value: 42 }
  - sgn:   { src: 100, dst_addr: 200 }
```
## Тестирование
```python
pip install pyyaml

python run.py tests/load_const.uasm --test && python run.py tests/mem_read.uasm --test && python run.py tests/mem_write.uasm --test && python run.py tests/unary_sgn.uasm --test
```