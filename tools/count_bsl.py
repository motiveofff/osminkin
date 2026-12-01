"""Подсчёт строк в выгруженных прикладных модулях 1С."""

from collections import Counter
from pathlib import Path
import re


STRUCTURAL = re.compile(
    r"(КонецЕсли|КонецЦикла|КонецПопытки|КонецФункции|КонецПроцедуры|Иначе|Исключение);?",
    re.IGNORECASE,
)


def included(line: str) -> bool:
    stripped = line.strip()
    return (
        bool(stripped)
        and not stripped.startswith(("//", "&", "#"))
        and re.search(r"\w", stripped) is not None
        and STRUCTURAL.fullmatch(stripped) is None
    )


def main() -> None:
    source = Path(__file__).resolve().parents[1] / "src"
    counts = Counter()
    for path in source.rglob("*.bsl"):
        module = path.read_text(encoding="utf-8-sig")
        counts[path.relative_to(source).parts[0]] += sum(map(included, module.splitlines()))

    for category, count in sorted(counts.items()):
        print(f"{category}: {count}")
    print(f"Всего: {sum(counts.values())}")


if __name__ == "__main__":
    main()
