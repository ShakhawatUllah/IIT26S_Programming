from datetime import datetime

MONTHS = (
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
)

WEEKDAYS = (
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday"
)

TIME_FORMATS = (
    "%Y-%m-%d %H:%M",
    "%Y-%m-%dT%H:%M",
    "%Y-%m-%d %H:%M:%S",
    "%Y-%m-%dT%H:%M:%S",
    "%Y-%m-%d",
    "%d.%m.%Y %H:%M",
    "%d/%m/%Y %H:%M",
)


def readTimestamps(PFilename: str, PTimestamps: list[datetime]) -> None:
    PTimestamps.clear()
    with open(PFilename, "r", encoding="utf-8-sig") as File:
        for Row in File:
            Row = Row.strip()
            if Row == "":
                continue
            for Format in TIME_FORMATS:
                try:
                    PTimestamps.append(datetime.strptime(Row, Format))
                    break
                except ValueError:
                    pass
            else:
                print(f"Skipped row: {Row!r}")
    return None


def calculateYears(PYear: int, PTimestamps: list[datetime]) -> int:
    Count = 0
    for Stamp in PTimestamps:
        if Stamp.year == PYear:
            Count += 1
    return Count


def calculateMonths(PMonth: str, PTimestamps: list[datetime]) -> int:
    Count = 0
    for Stamp in PTimestamps:
        if MONTHS[Stamp.month - 1] == PMonth:
            Count += 1
    return Count


def calculateWeekdays(PWeekday: str, PTimestamps: list[datetime]) -> int:
    Count = 0
    for Stamp in PTimestamps:
        if WEEKDAYS[Stamp.weekday()] == PWeekday:
            Count += 1
    return Count