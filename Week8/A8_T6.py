from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle


def showOptions() -> None:
    print("Options:")
    print("1 - Draw square")
    print("2 - Draw circle")
    print("3 - Save svg")
    print("0 - Exit")
    return None


def drawSquare(PDwg: Drawing) -> None:
    print("Insert square")
    Left = int(input("- Left edge position: "))
    Top = int(input("- Top edge position: "))
    Side = int(input("- Side length: "))
    Fill = input("- Fill color: ")
    Stroke = input("- Stroke color: ")
    PDwg.add(Rect(insert=(Left, Top), size=(Side, Side), fill=Fill, stroke=Stroke))
    return None


def drawCircle(PDwg: Drawing) -> None:
    print("Insert circle")
    X = int(input("- Center X coord: "))
    Y = int(input("- Center Y coord: "))
    Radius = int(input("- Radius: "))
    Fill = input("- Fill color: ")
    Stroke = input("- Stroke color: ")
    PDwg.add(Circle(center=(X, Y), r=Radius, fill=Fill, stroke=Stroke))
    return None


def saveSvg(PDwg: Drawing) -> None:
    Filename = input("Insert filename: ")
    print(f'Saving file to "{Filename}"')
    if input("Proceed (y/n)?: ").lower() == "y":
        PDwg.saveas(Filename, pretty=True, indent=2)
        print("Vector saved successfully!")
    return None


def main() -> None:
    Dwg = Drawing()
    print("Program starting.")
    while True:
        showOptions()
        Choice = input("Your choice: ")
        if Choice == "1":
            drawSquare(Dwg)
        elif Choice == "2":
            drawCircle(Dwg)
        elif Choice == "3":
            saveSvg(Dwg)
        elif Choice == "0":
            print("Exiting program.")
            print()
            break
        else:
            print("Unknown option.")
        print()
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()