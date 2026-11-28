"""Коды команд и формат команды УВМ (вариант 1).

Команда кодируется 5 байтами (little-endian):
    биты 0-2  — код команды (поле A)
    биты 3-39 — операнд (поле B)

Коды команд: LOAD_CONST = 5, LOAD_MEM = 0, STORE_MEM = 3, BSWAP_MEM = 7.
Соответствие мнемоник и кодов — в словаре OPCODES,
обратное соответствие для декодирования — в словаре MNEMONICS.
"""

OPCODE_BITS = 3
OPCODE_MASK = (1 << OPCODE_BITS) - 1
COMMAND_SIZE = 5

LOAD_CONST = 5
LOAD_MEM = 0
STORE_MEM = 3
BSWAP_MEM = 7

OPCODES = {
    'const': LOAD_CONST,
    'load': LOAD_MEM,
    'store': STORE_MEM,
    'bswap': BSWAP_MEM,
}

MNEMONICS = {code: name for name, code in OPCODES.items()}
