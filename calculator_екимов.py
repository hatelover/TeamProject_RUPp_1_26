# -*- coding: utf-8 -*-
"""Простой консольный калькулятор — Екимов Дмитрий, РУПП 1.26."""

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Деление на ноль!")
    return a / b

OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def calculate(a: float, op: str, b: float) -> float:
    if op not in OPERATIONS:
        raise ValueError(f"Неизвестная операция: {op}")
    return OPERATIONS[op](a, b)

if __name__ == "__main__":
    print("=== Калькулятор (Екимов Д., РУПП 1.26) ===")
    tests = [(12, "+", 8), (12, "-", 8), (12, "*", 8), (12, "/", 8)]
    for a, op, b in tests:
        print(f"{a} {op} {b} = {calculate(a, op, b)}")
