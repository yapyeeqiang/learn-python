x = 0
y = 1

match (x, y):
    case (0, 0):
        print("Origin")
    
    case (_, 0):
        print("X-axis")

    case (0, _):
        print("Y-axis")

    case (x, y) if x > 0 and y > 0:
        print("Quadrant I")

    case (x, y) if x > 0 and y < 0:
        print("Quadrant II")

    case (x, y) if x < 0 and y < 0:
        print("Quadrant III")

    case (x, y) if x < 0 and y > 0:
        print("Quadrant IV")