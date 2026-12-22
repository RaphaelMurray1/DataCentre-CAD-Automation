import ezdxf
import csv
from pathlib import Path

# Project file locations
project_folder = Path(__file__).parent
drawing_path = project_folder / "datacentre_layout.dxf"
output_path = project_folder / "equipment_schedule.csv"

# Illustrative engineering assumptions
power_per_rack = 8
power_usage_effectiveness = 1.4

# Read the actual CAD drawing
doc = ezdxf.readfile(drawing_path)
msp = doc.modelspace()

# Extract equipment and room geometry
racks = [
    entity
    for entity in msp.query("LWPOLYLINE")
    if entity.dxf.layer == "RACKS"
]

rooms = [
    entity
    for entity in msp.query("LWPOLYLINE")
    if entity.dxf.layer == "ROOM"
]

# Calculate dimensions from CAD geometry
def get_dimensions(entity):

    points = list(entity.get_points("xy"))

    width = max(p[0] for p in points) - min(
        p[0] for p in points
    )

    depth = max(p[1] for p in points) - min(
        p[1] for p in points
    )

    return width, depth


# Calculate room floor area
if len(rooms) != 1:
    raise ValueError("Expected exactly one room boundary.")

room_length, room_width = get_dimensions(rooms[0])
floor_area = room_length * room_width

if floor_area <= 0:
    raise ValueError("Room floor area must be positive.")

# Initialise equipment totals
total_footprint = 0
total_power = 0

# Generate CSV equipment schedule
with open(output_path, "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Equipment Reference",
        "Equipment Type",
        "Width (m)",
        "Depth (m)",
        "Footprint (m2)",
        "Illustrative Power (kW)"
    ])

    for i, rack in enumerate(racks, start=1):

        width, depth = get_dimensions(rack)
        footprint = width * depth

        total_footprint += footprint
        total_power += power_per_rack

        writer.writerow([
            f"R{i:02d}",
            "Server Rack",
            round(width, 2),
            round(depth, 2),
            round(footprint, 2),
            power_per_rack
        ])

    writer.writerow([
        "TOTAL",
        f"{len(racks)} Server Racks",
        "",
        "",
        round(total_footprint, 2),
        total_power
    ])

# Additional engineering calculations
rack_occupancy = (total_footprint / floor_area) * 100

power_density = total_power / floor_area

estimated_facility_power = (
    total_power * power_usage_effectiveness
)

estimated_overhead = (
    estimated_facility_power - total_power
)

annual_energy = estimated_facility_power * 8760

# Display engineering summary
print("--------------------------------")
print("DATACENTRE CAD AUTOMATION")
print("Version 0.2")
print("ENGINEERING EQUIPMENT SCHEDULE")
print("--------------------------------")

print(f"Room length: {room_length:.2f} m")
print(f"Room width: {room_width:.2f} m")
print(f"Total floor area: {floor_area:.2f} m2")
print(f"Server racks detected: {len(racks)}")
print(f"Total rack footprint: {total_footprint:.2f} m2")
print(f"Rack floor occupancy: {rack_occupancy:.2f}%")
print(f"Illustrative IT load: {total_power:.2f} kW")
print(f"IT power density: {power_density:.2f} kW/m2")
print(f"Assumed PUE: {power_usage_effectiveness}")
print(f"Estimated facility power: {estimated_facility_power:.2f} kW")
print(f"Estimated non-IT overhead: {estimated_overhead:.2f} kW")
print(f"Annual energy at constant load: {annual_energy:,.2f} kWh")

print("--------------------------------")
print("Equipment schedule successfully generated.")
print(f"Schedule saved to: {output_path}")
print("--------------------------------")