"""Проверка и подготовка данных для лабораторной работы № 6.

Скрипт не скачивает датасет из сети (он распространяется с материалами курса),
а проверяет наличие файла, его структуру и печатает сводку.

Использование:
    python src/download_data.py --variant V3
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

# Ожидаемые параметры датасетов по вариантам.
# Для варианта 3 используется credit_card_fraud_2026.csv.
VARIANTS = {
    "V3": {
        "file": "credit_card_fraud_2026.csv",
        "target": "is_fraud",
        "rows": 20_000,
        "description": "Определить мошеннические транзакции",
    },
}

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Проверка набора данных ЛР6")
    parser.add_argument(
        "--variant",
        default="V3",
        choices=sorted(VARIANTS),
        help="Номер варианта лабораторной работы (по умолчанию V3)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    spec = VARIANTS[args.variant]
    path = DATA_DIR / spec["file"]

    if not path.exists():
        print(f"[!] Файл не найден: {path}")
        print("    Положите файл датасета в папку data/ и запустите проверку снова.")
        print("    Подробности — в data/README.md.")
        return 1

    df = pd.read_csv(path)
    target = spec["target"]

    print(f"[+] Вариант: {args.variant} — {spec['description']}")
    print(f"[+] Файл: {path} ({path.stat().st_size / 1024:.0f} КБ)")
    print(f"[+] Размер: {df.shape[0]} строк × {df.shape[1]} столбцов")
    print(f"[+] Пропуски: {int(df.isna().sum().sum())}")

    if target not in df.columns:
        print(f"[!] В файле нет целевой переменной '{target}'")
        return 1

    counts = df[target].value_counts().sort_index()
    total = len(df)
    print(f"[+] Классы: {counts.to_dict()}")
    print(f"[+] Доля положительного класса: {counts.get(1, 0) / total:.2%}")

    if df.shape[0] != spec["rows"]:
        print(f"[!] Ожидалось {spec['rows']} строк, получено {df.shape[0]}")
        return 1

    print("[+] Проверка пройдена, данные готовы к работе")
    return 0


if __name__ == "__main__":
    sys.exit(main())
