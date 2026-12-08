# Ассемблер и интерпретатор УВМ

Практическая работа № 3, вариант № 9. Требуется Python 3.8 или новее.
Установка библиотеки и просмотр полей примера из спецификации:

```
python -m pip install -r requirements.txt
python uvm.py asm examples/spec.yaml spec.bin --fields --test
python -m unittest discover -s tests -v
```

Исходный файл YAML содержит ключ `program` со списком команд.
Порядок строк задаёт порядок исполнения. В одной команде указываются
мнемоника `op` и её именованные операнды.

| Команда | Действие | Длина |
|---|---|---|
| `load dst, value` | R[dst] ← константа | 4 байта |
| `read offset, dst, base` | R[dst] ← M[R[base] + offset] | 5 байт |
| `write addr, src` | M[addr] ← R[src] | 3 байта |
| `sgn dst, ptr` | R[dst] ← знак M[R[ptr]] | 3 байта |

В `src/isa.py` перечислены коды операций, размеры команд и полей.
`parse_program` и `parse_instruction` в `src/assembler.py` проверяют YAML
и возвращают кортежи числовых полей в порядке A, B, C, D.

`encode` в `src/codec.py` помещает A в младшие три бита и добавляет
остальные поля сдвигами. Младший байт записывается первым (little-endian).
Ассемблер выводит число команд. Ключ `--fields` показывает поля,
а `--test` печатает байты каждой команды отдельной строкой.
