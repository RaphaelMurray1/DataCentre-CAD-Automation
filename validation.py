import ezdxf
from pathlib import Path
from itertools import combinations


def get_bounds(entity):
    points = list(entity.get_points("xy"))

    return (
        min(p[0] for p in points),
        min(p[1] for p in points),
        max(p[0] for p in points),
        max(p[1] for p in points)
    )


def validate_drawing(
    drawing_path,
    expected_racks=24,
    minimum_aisle=1.2,
    tolerance=0.000001
):

    doc = ezdxf.readfile(drawing_path)
    msp = doc.modelspace()

    rooms = [
        get_bounds(entity)
        for entity in msp.query("LWPOLYLINE")
        if entity.dxf.layer == "ROOM"
    ]

    racks = [
        get_bounds(entity)
        for entity in msp.query("LWPOLYLINE")
        if entity.dxf.layer == "RACKS"
    ]

    errors = []

    # Check 1: Room boundary
    if len(rooms) != 1:
        errors.append("Incorrect number of room boundaries.")

    # Check 2: Rack quantity
    if len(racks) != expected_racks:
        errors.append(
            f"Expected {expected_racks} racks, found {len(racks)}."
        )

    # Check 3: Racks outside room boundary
    if len(rooms) == 1:
        room = rooms[0]

        for i, rack in enumerate(racks, start=1):
            if (
                rack[0] < room[0] - tolerance
                or rack[1] < room[1] - tolerance
                or rack[2] > room[2] + tolerance
                or rack[3] > room[3] + tolerance
            ):
                errors.append(f"Rack {i} is outside the room.")

    # Check 4: Overlapping racks
    for (i, a), (j, b) in combinations(
        enumerate(racks, start=1), 2
    ):
        overlap_x = min(a[2], b[2]) - max(a[0], b[0])
        overlap_y = min(a[3], b[3]) - max(a[1], b[1])

        if overlap_x > tolerance and overlap_y > tolerance:
            errors.append(f"Rack {i} overlaps Rack {j}.")

    # Check 5: Clearance between rack rows
    rows = sorted(set(
        (round(r[1], 6), round(r[3], 6))
        for r in racks
    ))

    for i in range(len(rows) - 1):
        clearance = rows[i + 1][0] - rows[i][1]

        if clearance < minimum_aisle - tolerance:
            errors.append(
                f"Insufficient aisle clearance: {clearance:.2f} m"
            )

    return {
        "expected_racks": expected_racks,
        "detected_racks": len(racks),
        "minimum_aisle": minimum_aisle,
        "errors": errors
    }


def main():

    drawing_path = Path(__file__).parent / "datacentre_layout.dxf"

    results = validate_drawing(drawing_path)

    print("--------------------------------")
    print("DATACENTRE CAD AUTOMATION")
    print("ENGINEERING QA/QC REPORT")
    print("--------------------------------")

    print(f"Expected racks: {results['expected_racks']}")
    print(f"Detected racks: {results['detected_racks']}")
    print(f"Minimum aisle requirement: {results['minimum_aisle']} m")
    print(f"Errors detected: {len(results['errors'])}")

    if results["errors"]:
        print("VALIDATION STATUS: FAILED")

        for error in results["errors"]:
            print(f"- {error}")

    else:
        print("VALIDATION STATUS: PASSED")
        print("All implemented geometric checks passed.")

    print("--------------------------------")


if __name__ == "__main__":
    main()