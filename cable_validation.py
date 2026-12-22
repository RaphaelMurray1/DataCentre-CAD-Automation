from pathlib import Path
import ezdxf
import sys

INPUT_DXF = "datacentre_cable_layout.dxf"

ROOM_LENGTH = 20
ROOM_WIDTH = 15

EXPECTED_RACKS = 24
EXPECTED_TRAYS = 5

errors = []

print("====================================")
print("DATACENTRE CABLE ROUTING QA/QC")
print("====================================")

# Check drawing exists

if not Path(INPUT_DXF).exists():
    print("ERROR: Cable-routing DXF not found.")
    sys.exit(1)

doc = ezdxf.readfile(INPUT_DXF)
msp = doc.modelspace()

# Check required layers

required_layers = [
    "CABLE_TRAY",
    "CABLE_DROPS",
    "CABLE_LABELS"
]

existing_layers = {
    layer.dxf.name for layer in doc.layers
}

for layer in required_layers:
    if layer in existing_layers:
        print(f"PASS: Layer {layer} exists.")
    else:
        print(f"FAIL: Layer {layer} missing.")
        errors.append(f"Missing layer: {layer}")

# Count cable drops

drops = [
    entity for entity in msp
    if entity.dxf.layer == "CABLE_DROPS"
    and entity.dxftype() == "LINE"
]

print(f"Detected cable drops: {len(drops)}")

if len(drops) == EXPECTED_RACKS:
    print("PASS: Correct number of cable drops.")
else:
    print("FAIL: Incorrect number of cable drops.")
    errors.append("Incorrect cable drop quantity.")

# Count cable tray components

trays = [
    entity for entity in msp
    if entity.dxf.layer == "CABLE_TRAY"
]

print(f"Detected cable tray components: {len(trays)}")

if len(trays) == EXPECTED_TRAYS:
    print("PASS: Correct number of cable tray components.")
else:
    print("FAIL: Incorrect cable tray quantity.")
    errors.append("Incorrect cable tray quantity.")

# Check cable geometry is within room boundaries

points = []

for entity in msp:

    if entity.dxf.layer not in [
        "CABLE_TRAY",
        "CABLE_DROPS",
        "CABLE_LABELS"
    ]:
        continue

    if entity.dxftype() == "LINE":

        points.extend([
            entity.dxf.start,
            entity.dxf.end
        ])

    elif entity.dxftype() == "LWPOLYLINE":

        points.extend([
            point[:2]
            for point in entity.get_points("xy")
        ])

    elif entity.dxftype() == "TEXT":

        points.append(entity.dxf.insert)

outside_points = []

for point in points:

    x = point[0]
    y = point[1]

    if not (
        0 <= x <= ROOM_LENGTH
        and 0 <= y <= ROOM_WIDTH
    ):
        outside_points.append((x, y))

if not outside_points:
    print("PASS: Cable geometry remains inside room boundaries.")
else:
    print("FAIL: Cable geometry outside room boundaries.")
    errors.append("Cable geometry outside room.")

# Final result

print("------------------------------------")

if errors:

    print("VALIDATION STATUS: FAILED")

    for error in errors:
        print(f"- {error}")

    sys.exit(1)

else:

    print("VALIDATION STATUS: PASSED")
    print("All implemented cable-routing checks passed.")

print("====================================")