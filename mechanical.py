import ezdxf
import csv
import math
import matplotlib.pyplot as plt

from pathlib import Path
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend


# -----------------------------------
# PROJECT FILE LOCATIONS
# -----------------------------------

project_folder = Path(__file__).parent

layout_path = project_folder / "datacentre_layout.dxf"

mechanical_path = project_folder / "mechanical_layout.dxf"

preview_path = project_folder / "mechanical_preview.png"

schedule_path = project_folder / "mechanical_schedule.csv"


# -----------------------------------
# ILLUSTRATIVE DESIGN ASSUMPTIONS
# -----------------------------------

power_per_rack = 8

heat_conversion_factor = 1.0

cooling_margin = 1.20

cooling_unit_capacity = 50

redundancy_units = 1

cooling_unit_width = 1.2

cooling_unit_depth = 1.0


# -----------------------------------
# READ EXISTING CAD DRAWING
# -----------------------------------

doc = ezdxf.readfile(layout_path)

msp = doc.modelspace()


def get_bounds(entity):

    points = list(entity.get_points("xy"))

    return (
        min(p[0] for p in points),
        min(p[1] for p in points),
        max(p[0] for p in points),
        max(p[1] for p in points)
    )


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


if len(rooms) != 1:

    raise ValueError(
        "Expected exactly one room boundary."
    )


if not racks:

    raise ValueError(
        "No server racks found."
    )


room = rooms[0]

room_length = room[2] - room[0]

room_width = room[3] - room[1]

rack_count = len(racks)


# -----------------------------------
# MECHANICAL ENGINEERING CALCULATIONS
# -----------------------------------

total_it_load = rack_count * power_per_rack

estimated_heat_load = (
    total_it_load * heat_conversion_factor
)

required_cooling = (
    estimated_heat_load * cooling_margin
)

active_units = math.ceil(
    required_cooling / cooling_unit_capacity
)

total_cooling_units = (
    active_units + redundancy_units
)

installed_capacity = (
    total_cooling_units * cooling_unit_capacity
)

available_capacity = (
    active_units * cooling_unit_capacity
)


# -----------------------------------
# CREATE MECHANICAL CAD LAYERS
# -----------------------------------

layers = {
    "COOLING_EQUIPMENT": 5,
    "COOLING_LABELS": 2,
    "COLD_AISLES": 4,
    "HOT_AISLES": 1,
    "COOLING_SUPPLY": 4,
    "COOLING_RETURN": 1
}

for name, colour in layers.items():

    if name not in doc.layers:

        doc.layers.new(
            name,
            dxfattribs={"color": colour}
        )


# -----------------------------------
# CAD DRAWING FUNCTIONS
# -----------------------------------

def rectangle(x, y, width, depth, layer):

    points = [
        (x, y),
        (x + width, y),
        (x + width, y + depth),
        (x, y + depth)
    ]

    msp.add_lwpolyline(
        points,
        close=True,
        dxfattribs={"layer": layer}
    )


def label(text, x, y, height=0.18):

    msp.add_text(
        text,
        dxfattribs={
            "height": height,
            "insert": (x, y),
            "layer": "COOLING_LABELS"
        }
    )


def route(points, layer):

    msp.add_lwpolyline(
        points,
        dxfattribs={"layer": layer}
    )


# -----------------------------------
# IDENTIFY CONCEPTUAL AISLE ZONES
# -----------------------------------

rows = sorted(set(
    (round(r[1], 6), round(r[3], 6))
    for r in racks
))

rack_left = min(r[0] for r in racks)

rack_right = max(r[2] for r in racks)

rack_top = max(r[3] for r in racks)

rack_bottom = min(r[1] for r in racks)


for i in range(len(rows) - 1):

    aisle_start = rows[i][1]

    aisle_end = rows[i + 1][0]

    aisle_depth = aisle_end - aisle_start

    if aisle_depth <= 0:

        continue

    if i % 2 == 0:

        layer = "COLD_AISLES"

        aisle_name = "COLD AISLE"

    else:

        layer = "HOT_AISLES"

        aisle_name = "HOT AISLE"

    rectangle(
        rack_left,
        aisle_start,
        rack_right - rack_left,
        aisle_depth,
        layer
    )

    label(
        aisle_name,
        rack_left + 0.3,
        aisle_start + aisle_depth / 2
    )


# -----------------------------------
# POSITION COOLING EQUIPMENT
# -----------------------------------

cooling_schedule = []

equipment_x = room[2] - 2.2

equipment_spacing = 1.7

start_y = room[1] + 1.0

last_unit_top = (
    start_y
    + (total_cooling_units - 1)
    * equipment_spacing
    + cooling_unit_depth
)


# Simplified equipment placement checks

if equipment_x <= rack_right + 1.0:

    raise ValueError(
        "Insufficient space for cooling equipment."
    )


if last_unit_top > room[3] - 0.5:

    raise ValueError(
        "Cooling equipment exceeds available room space."
    )


for i in range(total_cooling_units):

    y = start_y + i * equipment_spacing

    reference = f"CU-{i + 1:02d}"

    if i < active_units:

        status = "Duty"

    else:

        status = "Standby"

    rectangle(
        equipment_x,
        y,
        cooling_unit_width,
        cooling_unit_depth,
        "COOLING_EQUIPMENT"
    )

    label(
        reference,
        equipment_x + 0.1,
        y + 0.65
    )

    label(
        status,
        equipment_x + 0.1,
        y + 0.25
    )

    cooling_schedule.append([
        reference,
        "Conceptual Cooling Unit",
        cooling_unit_capacity,
        status
    ])


# -----------------------------------
# CONCEPTUAL COOLING ROUTES
# -----------------------------------

supply_x = equipment_x - 0.7

return_x = equipment_x - 1.2


route(
    [
        (supply_x, start_y),
        (supply_x, last_unit_top)
    ],
    "COOLING_SUPPLY"
)


route(
    [
        (return_x, start_y),
        (return_x, last_unit_top)
    ],
    "COOLING_RETURN"
)


for i in range(len(rows) - 1):

    aisle_y = (
        rows[i][1] + rows[i + 1][0]
    ) / 2

    if i % 2 == 0:

        route(
            [
                (supply_x, aisle_y),
                (rack_right + 0.5, aisle_y)
            ],
            "COOLING_SUPPLY"
        )

    else:

        route(
            [
                (return_x, aisle_y),
                (rack_right + 0.5, aisle_y)
            ],
            "COOLING_RETURN"
        )


# -----------------------------------
# ADD DRAWING NOTES
# -----------------------------------

label(
    f"IT HEAT LOAD: {estimated_heat_load:.1f} kW",
    room[0] + 0.5,
    room[3] - 0.7,
    0.22
)

label(
    f"COOLING DEMAND: {required_cooling:.1f} kW",
    room[0] + 0.5,
    room[3] - 1.1,
    0.22
)

label(
    f"COOLING UNITS: {active_units} DUTY + "
    f"{redundancy_units} STANDBY",
    room[0] + 0.5,
    room[3] - 1.5,
    0.22
)

label(
    "CONCEPTUAL MECHANICAL LAYOUT",
    room[0] + 0.5,
    room[3] - 1.9,
    0.22
)


# -----------------------------------
# EXPORT MECHANICAL CAD DRAWING
# -----------------------------------

doc.saveas(mechanical_path)


# -----------------------------------
# EXPORT MECHANICAL EQUIPMENT SCHEDULE
# -----------------------------------

with open(
    schedule_path,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "Equipment Reference",
        "Equipment Type",
        "Illustrative Capacity (kW)",
        "Operating Status"
    ])

    writer.writerows(cooling_schedule)

    writer.writerow([
        "TOTAL INSTALLED",
        f"{total_cooling_units} Units",
        installed_capacity,
        ""
    ])


# -----------------------------------
# GENERATE MECHANICAL PREVIEW
# -----------------------------------

fig, ax = plt.subplots(
    figsize=(16, 10)
)

context = RenderContext(doc)

backend = MatplotlibBackend(ax)

Frontend(
    context,
    backend
).draw_layout(
    msp,
    finalize=True
)

ax.set_aspect("equal")

fig.suptitle(
    "DataCentre CAD Automation | Mechanical Layout",
    fontsize=16,
    fontweight="bold"
)

fig.text(
    0.5,
    0.02,
    "Conceptual engineering prototype - Not for construction",
    ha="center",
    fontsize=10
)

fig.savefig(
    preview_path,
    dpi=300,
    bbox_inches="tight"
)


# -----------------------------------
# DISPLAY ENGINEERING RESULTS
# -----------------------------------

print("--------------------------------")
print("DATACENTRE CAD AUTOMATION")
print("Version 0.4")
print("MECHANICAL AND COOLING SYSTEM")
print("--------------------------------")

print(f"Server racks: {rack_count}")

print(
    f"Estimated IT heat load: "
    f"{estimated_heat_load:.2f} kW"
)

print(
    f"Required cooling capacity: "
    f"{required_cooling:.2f} kW"
)

print(
    f"Cooling capacity per unit: "
    f"{cooling_unit_capacity} kW"
)

print(f"Duty cooling units: {active_units}")

print(f"Standby units: {redundancy_units}")

print(f"Total cooling units: {total_cooling_units}")

print(
    f"Installed cooling capacity: "
    f"{installed_capacity:.2f} kW"
)

print(
    f"Available duty capacity: "
    f"{available_capacity:.2f} kW"
)

print("--------------------------------")

if available_capacity >= required_cooling:

    print("ILLUSTRATIVE CAPACITY CHECK: PASSED")

else:

    print("ILLUSTRATIVE CAPACITY CHECK: FAILED")

print("--------------------------------")

print("Mechanical CAD drawing generated.")

print("Mechanical equipment schedule generated.")

print(f"DXF: {mechanical_path}")

print(f"PNG: {preview_path}")

print(f"CSV: {schedule_path}")

plt.show()