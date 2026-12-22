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
sld_path = project_folder / "electrical_sld.dxf"
preview_path = project_folder / "electrical_sld.png"
schedule_path = project_folder / "electrical_schedule.csv"


# -----------------------------------
# ENGINEERING DESIGN ASSUMPTIONS
# -----------------------------------

power_per_rack = 8
racks_per_pdu = 8
assumed_pue = 1.4


# -----------------------------------
# READ EXISTING DATA CENTRE DRAWING
# -----------------------------------

layout_doc = ezdxf.readfile(layout_path)
layout_msp = layout_doc.modelspace()

racks = [
    entity
    for entity in layout_msp.query("LWPOLYLINE")
    if entity.dxf.layer == "RACKS"
]

rack_count = len(racks)

if rack_count == 0:
    raise ValueError("No server racks found in CAD drawing.")


# -----------------------------------
# ELECTRICAL LOAD CALCULATIONS
# -----------------------------------

total_it_load = rack_count * power_per_rack

estimated_facility_load = total_it_load * assumed_pue

non_it_load = estimated_facility_load - total_it_load

pdu_count = math.ceil(rack_count / racks_per_pdu)


# -----------------------------------
# CREATE ELECTRICAL CAD DRAWING
# -----------------------------------

doc = ezdxf.new("R2010")
msp = doc.modelspace()

doc.layers.new(
    "ELECTRICAL_EQUIPMENT",
    dxfattribs={"color": 4}
)

doc.layers.new(
    "POWER_CONNECTIONS",
    dxfattribs={"color": 7}
)

doc.layers.new(
    "EQUIPMENT_LABELS",
    dxfattribs={"color": 2}
)


# -----------------------------------
# DRAWING FUNCTIONS
# -----------------------------------

def equipment_box(x, y, width, height, label, detail=""):

    points = [
        (x, y),
        (x + width, y),
        (x + width, y + height),
        (x, y + height)
    ]

    msp.add_lwpolyline(
        points,
        close=True,
        dxfattribs={
            "layer": "ELECTRICAL_EQUIPMENT"
        }
    )

    msp.add_text(
        label,
        dxfattribs={
            "height": 0.23,
            "insert": (x + 0.2, y + 0.85),
            "layer": "EQUIPMENT_LABELS"
        }
    )

    if detail:
        msp.add_text(
            detail,
            dxfattribs={
                "height": 0.19,
                "insert": (x + 0.2, y + 0.35),
                "layer": "EQUIPMENT_LABELS"
            }
        )


def connection(x1, y1, x2, y2):

    msp.add_line(
        (x1, y1),
        (x2, y2),
        dxfattribs={
            "layer": "POWER_CONNECTIONS"
        }
    )


# -----------------------------------
# DRAW MAIN ELECTRICAL DISTRIBUTION
# -----------------------------------

spacing = 6

diagram_centre = (
    (pdu_count - 1) * spacing
) / 2

main_x = diagram_centre - 2.5


equipment_box(
    main_x, 18, 5, 1.5,
    "UTILITY SUPPLY",
    f"Facility load: {estimated_facility_load:.1f} kW"
)

equipment_box(
    main_x, 15, 5, 1.5,
    "TRANSFORMER",
    "Rating: not specified"
)

equipment_box(
    main_x, 12, 5, 1.5,
    "MAIN SWITCHGEAR",
    "Conceptual distribution"
)

equipment_box(
    main_x, 9, 5, 1.5,
    "UPS SYSTEM",
    f"IT load: {total_it_load} kW"
)


# Main equipment connections

connection(
    diagram_centre, 18,
    diagram_centre, 16.5
)

connection(
    diagram_centre, 15,
    diagram_centre, 13.5
)

connection(
    diagram_centre, 12,
    diagram_centre, 10.5
)

connection(
    diagram_centre, 9,
    diagram_centre, 7.5
)


# -----------------------------------
# NON-IT DISTRIBUTION BRANCH
# -----------------------------------

non_it_x = -6

equipment_box(
    non_it_x, 9, 5, 1.5,
    "NON-IT SERVICES",
    f"Estimated: {non_it_load:.1f} kW"
)

connection(
    main_x, 12.75,
    non_it_x + 2.5, 12.75
)

connection(
    non_it_x + 2.5, 12.75,
    non_it_x + 2.5, 10.5
)


# -----------------------------------
# DRAW PDU DISTRIBUTION BUS
# -----------------------------------

connection(
    0, 7.5,
    (pdu_count - 1) * spacing, 7.5
)


# -----------------------------------
# GENERATE PDU AND SERVER RACK GROUPS
# -----------------------------------

equipment_schedule = []

remaining_racks = rack_count

for i in range(pdu_count):

    group_racks = min(
        racks_per_pdu,
        remaining_racks
    )

    group_load = group_racks * power_per_rack

    centre_x = i * spacing

    box_x = centre_x - 2.5

    pdu_reference = f"PDU-{i + 1:02d}"

    equipment_box(
        box_x, 4.5, 5, 1.5,
        pdu_reference,
        f"Assigned load: {group_load} kW"
    )

    equipment_box(
        box_x, 1.5, 5, 1.5,
        f"RACK GROUP {i + 1}",
        f"{group_racks} racks | {group_load} kW"
    )

    connection(
        centre_x, 7.5,
        centre_x, 6
    )

    connection(
        centre_x, 4.5,
        centre_x, 3
    )

    equipment_schedule.append([
        pdu_reference,
        group_racks,
        power_per_rack,
        group_load
    ])

    remaining_racks -= group_racks


# -----------------------------------
# EXPORT ELECTRICAL CAD FILE
# -----------------------------------

doc.saveas(sld_path)


# -----------------------------------
# EXPORT ELECTRICAL LOAD SCHEDULE
# -----------------------------------

with open(
    schedule_path,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "PDU Reference",
        "Assigned Server Racks",
        "Power Per Rack (kW)",
        "Assigned IT Load (kW)"
    ])

    writer.writerows(equipment_schedule)

    writer.writerow([
        "TOTAL",
        rack_count,
        "",
        total_it_load
    ])


# -----------------------------------
# GENERATE VISUAL PREVIEW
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
    "DataCentre CAD Automation | Electrical SLD",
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
print("Version 0.3")
print("ELECTRICAL DISTRIBUTION SYSTEM")
print("--------------------------------")

print(f"Server racks detected: {rack_count}")
print(f"Power per rack: {power_per_rack} kW")
print(f"Total IT load: {total_it_load} kW")

print(
    f"Estimated facility load: "
    f"{estimated_facility_load:.2f} kW"
)

print(
    f"Estimated non-IT load: "
    f"{non_it_load:.2f} kW"
)

print(f"PDU groups required: {pdu_count}")

print("--------------------------------")
print("Electrical single-line diagram generated.")
print("Electrical equipment schedule generated.")
print("--------------------------------")

print(f"DXF: {sld_path}")
print(f"PNG: {preview_path}")
print(f"CSV: {schedule_path}")

plt.show()