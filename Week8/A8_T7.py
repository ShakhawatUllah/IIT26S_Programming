
import svgwrite
import math
import os

def drawSquare(dwg):
    print("\nInsert square")

    x = int(input("Left edge position: "))
    y = int(input("Top edge position: "))
    side = int(input("Side length: "))

    fill = input("Insert fill: ")
    stroke = input("Insert stroke: ")

    square = svgwrite.shapes.Rect(
        insert=(x, y),
        size=(side, side),
        fill=fill,
        stroke=stroke
    )

    dwg.add(square)
    print("Square created successfully!")

def drawCircle(dwg):
    print("\nInsert circle")

    x = int(input("Center X position: "))
    y = int(input("Center Y position: "))
    radius = int(input("Radius: "))

    fill = input("Insert fill: ")
    stroke = input("Insert stroke: ")

    circle = svgwrite.shapes.Circle(
        center=(x, y),
        r=radius,
        fill=fill,
        stroke=stroke
    )

    dwg.add(circle)
    print("Circle created successfully!")

def drawHexagon(dwg):
    print("\nInsert hexagon details:")

    cx = float(input("Middle point X: "))
    cy = float(input("Middle point Y: "))

    apothem = float(input("Apothem length: "))

    fill = input("Insert fill: ")
    stroke = input("Insert stroke: ")

    # Calculate circumradius
    R = apothem / math.cos(math.radians(30))

    # Calculate six corner points
    points = []

    for i in range(6):

        angle = math.radians(-60 + i * 60)

        x = cx + R * math.cos(angle)
        y = cy + R * math.sin(angle)

        points.append((round(x), round(y)))

    # Create polygon
    hexagon = svgwrite.shapes.Polygon(
        points=points,
        fill=fill,
        stroke=stroke
    )

    dwg.add(hexagon)

    print("Hexagon created successfully!")

def saveSvg(dwg):

    filename = input("Insert filename: ")

    if not filename.endswith(".svg"):
        filename += ".svg"

    confirm_filename = input("Repeat filename: ")

    if confirm_filename != filename:
        print("Filename does not match!")
        return

    if os.path.exists(filename):
        overwrite = input("File exists. Overwrite? (y/n): ")

        if overwrite.lower() != "y":
            print("Saving cancelled.")
            return

    proceed = input("Proceed (y/n)? ")

    if proceed.lower() == "y":
        dwg.saveas(filename, pretty=True, indent=2)
        print("Vector saved successfully!")

    else:
        print("Saving cancelled.")

def main():

    print("Program starting.")

    # Initialize drawing
    dwg = svgwrite.Drawing(size=("500px", "500px"))

    while True:

        print("\nOptions:")
        print("1 -- Draw square")
        print("2 -- Draw circle")
        print("3 -- Draw hexagon")
        print("4 -- Save svg")
        print("0 -- Exit")

        choice = input("Your choice: ")

        if choice == "1":
            drawSquare(dwg)

        elif choice == "2":
            drawCircle(dwg)

        elif choice == "3":
            drawHexagon(dwg)

        elif choice == "4":
            saveSvg(dwg)

        elif choice == "0":
            print("Exiting program.")
            break

        else:
            print("Invalid choice!")

    print("\nProgram ending.")

if __name__ == "__main__":
    main()