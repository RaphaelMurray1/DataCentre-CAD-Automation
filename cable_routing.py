import ezdxf
from math import ceil

# ==========================================
# DATACENTRE CABLE ROUTING AUTOMATION
# Version 0.1
# ==========================================

INPUT_DXF = "datacentre_layout.dxf"
OUTPUT_DXF = "datacentre_cable_layout.dxf"

# Original design parameters
room_length = 20
room_width = 15

rack_count = 24
racks_per_row = 8

rack_width = 0.6
rack_depth = 1.2

rack_start_x = 1.0
rack_start_y = 1.0

aisle_clearance = 1.2

# Cable tray positioning
tray_offset = 0.15
trunk_x = 6.5
trunk_y = 8.0

# ==========================================
# LOAD EXISTING CAD DRAWING
# ==========================================

doc = ezdxf.readfile(INPUT_DXF)
msp = doc.modelspace()

# ==========================================
# CREATE CABLE ROUTING LAYERS
# ==========================================

if not doc.layers.has_entry("CABLE_TRAY"):
    doc.layers.new(
        "CABLE_TRAY",
        dxfattribs={"color": 6}
    )

if not doc.layers.has_entry("CABLE_DROPS"):
    doc.layers.new(
        "CABLE_DROPS",
        dxfattribs={"color": 3}
    )

if not doc.layers.has_entry("CABLE_LABELS"):
    doc.layers.new(
        "CABLE_LABELS",
        dxfattribs={"color": 2}
    )

# ==========================================
# GENERATE RACK CABLE ROUTES
# ==========================================

row_count = ceil(rack_count / racks_per_row)

rack_drops = 0

for row in range(row_count):

    rack_y = rack_start_y + row * (
        rack_depth + aisle_clearance
    )

    tray_y = rack_y + rack_depth + tray_offset

    # Horizontal cable tray behind rack row

    msp.add_lwpolyline(
        [
            (rack_start_x, tray_y),
            (trunk_x, tray_y)
        ],
        dxfattribs={"layer": "CABLE_TRAY"}
    )

    # Individual cable drops from each rack

    for column in range(racks_per_row):

        rack_index = row * racks_per_row + column

        if rack_index >= rack_count:
            break

        rack_x = rack_start_x + column * rack_width

        rack_centre_x = rack_x + rack_width / 2

        rack_top_y = rack_y + rack_depth

        msp.add_line(
            (rack_centre_x, rack_top_y),
            (rack_centre_x, tray_y),
            dxfattribs={"layer": "CABLE_DROPS"}
        )

        rack_drops += 1

    # Row identification

    msp.add_text(
        f"RACK ROW {row + 1} CABLE TRAY",
        dxfattribs={
            "height": 0.18,
            "layer": "CABLE_LABELS",
            "insert": (rack_start_x, tray_y + 0.08)
        }
    )

# ==========================================
# MAIN CABLE TRAY ROUTING
# ==========================================

first_tray_y = rack_start_y + rack_depth + tray_offset

last_rack_y = rack_start_y + (
    (row_count - 1) * (rack_depth + aisle_clearance)
)

last_tray_y = last_rack_y + rack_depth + tray_offset

# Vertical main cable riser

msp.add_line(
    (trunk_x, first_tray_y),
    (trunk_x, trunk_y),
    dxfattribs={"layer": "CABLE_TRAY"}
)

# Main horizontal cable route

msp.add_line(
    (trunk_x, trunk_y),
    (room_length - 1, trunk_y),
    dxfattribs={"layer": "CABLE_TRAY"}
)

# Main route label

msp.add_text(
    "MAIN CABLE TRAY - TO ELECTRICAL DISTRIBUTION",
    dxfattribs={
        "height": 0.22,
        "layer": "CABLE_LABELS",
        "insert": (8.0, trunk_y + 0.25)
    }
)

# ==========================================
# ENGINEERING INFORMATION
# ==========================================

msp.add_text(
    "CONCEPTUAL CABLE ROUTING",
    dxfattribs={
        "height": 0.25,
        "layer": "CABLE_LABELS",
        "insert": (8.0, 9.0)
    }
)

msp.add_text(
    "24 SERVER RACKS - 3 ROWS",
    dxfattribs={
        "height": 0.20,
        "layer": "CABLE_LABELS",
        "insert": (8.0, 8.65)
    }
)

# ==========================================
# SAVE UPDATED CAD DRAWING
# ==========================================

doc.saveas(OUTPUT_DXF)

# ==========================================
# DISPLAY RESULTS
# ==========================================

print("====================================")
print("DATACENTRE CABLE ROUTING AUTOMATION")
print("Version 0.1")
print("====================================")

print(f"Server racks: {rack_count}")
print(f"Rack rows: {row_count}")
print(f"Individual cable drops: {rack_drops}")
print("Main cable riser: Generated")
print("Horizontal cable trays: Generated")

print("Cable routing drawing successfully generated.")

print(f"Drawing saved to: {OUTPUT_DXF}")

print("====================================")