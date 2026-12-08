"""Исполнение программы в общей памяти команд и данных."""

from .codec import decode
from .isa import BY_OPCODE, CONST_BITS, FORMATS, OP_BITS, REGISTER_COUNT, mask


MEMORY_SIZE = 1 << 21
BYTE_MAX = 255
LOAD = FORMATS["load"].opcode
READ = FORMATS["read"].opcode
WRITE = FORMATS["write"].opcode
SGN = FORMATS["sgn"].opcode


def check_address(address):
    """Проверяет границы адресного пространства."""
    if not 0 <= address < MEMORY_SIZE:
        raise ValueError(f"адрес вне памяти: {address}")


class Machine:
    """Регистры и общая память. Каждая ячейка данных хранит целое число."""

    def __init__(self, code):
        if len(code) > MEMORY_SIZE:
            raise ValueError("программа не помещается в память")
        self.memory = dict(enumerate(code))
        self.registers = [0] * REGISTER_COUNT
        self.end = len(code)
        self.pc = 0

    def read(self, address):
        """Возвращает ноль для ещё не записанной ячейки."""
        check_address(address)
        return self.memory.get(address, 0)

    def fetch(self):
        """Извлекает следующую команду из текущего содержимого памяти."""
        opcode = self.read(self.pc) & mask(OP_BITS)
        fmt = BY_OPCODE.get(opcode)
        if fmt is None:
            raise ValueError(f"неизвестный код операции {opcode}")
        stop = self.pc + fmt.size
        if stop > self.end:
            raise ValueError("неполная команда")
        cells = [self.memory[i] for i in range(self.pc, stop)]
        if any(not 0 <= value <= BYTE_MAX for value in cells):
            raise ValueError("ячейка команды не содержит байт")
        return decode(bytes(cells), fmt), stop

    def execute(self, fields):
        """Изменяет регистры и память согласно полям команды."""
        opcode, b, c, *rest = fields
        if opcode == LOAD:
            sign_bit = 1 << (CONST_BITS - 1)
            self.registers[b] = (c ^ sign_bit) - sign_bit
        elif opcode == READ:
            self.registers[c] = self.read(self.registers[rest[0]] + b)
        elif opcode == WRITE:
            self.memory[b] = self.registers[c]
        elif opcode == SGN:
            value = self.read(self.registers[c])
            self.registers[b] = (value > 0) - (value < 0)

    def run(self):
        """Исполняет команды до конца загруженной программы."""
        while self.pc < self.end:
            try:
                fields, stop = self.fetch()
                self.execute(fields)
            except ValueError as error:
                raise ValueError(f"PC={self.pc}: {error}") from error
            self.pc = stop

    def dump(self, first, last):
        """Возвращает содержимое ячеек от first до last включительно."""
        check_address(first)
        check_address(last)
        if first > last:
            raise ValueError("начало диапазона больше конца")
        return {addr: self.read(addr) for addr in range(first, last + 1)}
