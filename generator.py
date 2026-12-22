import ezdxf
from ezdxf import units
from pathlib import Path

# Create a new CAD drawing
doc = ezdxf.new("R2010")
doc.units = units.M
msp = doc.modelspace()

# Data centre design parameters (metres)
room_length = 20
room_width = 15

rack_width = 0.6
rack_depth = 1.2
rack_count = 24

racks_per_row = 8
aisle_clearance = 1.2
power_per_rack = 8

# Create CAD layers
doc.layers.new("ROOM", dxfattribs={"color": 7})
doc.layers.new("RACKS", dxfattribs={"color": 4})
doc.layers.new("LABELS", dxfattribs={"color": 2})

# Function for drawing rectangular components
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

# Generate room boundary
rectangle(
    0, 0,
    room_length,
    room_width,
    "ROOM"
)

# Generate server racks
for i in range(rack_count):

    x = 1 + (i % racks_per_row) * rack_width

    y = 1 + (i // racks_per_row) * (
        rack_depth + aisle_clearance
    )

    rectangle(
        x, y,
        rack_width,
        rack_depth,
        "RACKS"
    )

    msp.add_text(
        f"R{i + 1}",
        dxfattribs={
            "height": 0.15,
            "layer": "LABELS",
            "insert": (x + 0.1, y + 0.5)
        }
    )

# Engineering calculations
floor_area = room_length * room_width
total_it_load = rack_count * power_per_rack
rack_footprint = rack_count * rack_width * rack_depth

# Export CAD drawing
output_path = Path(__file__).parent / "datacentre_layout.dxf"
doc.saveas(output_path)

# Display project results
print("--------------------------------")
print("DATACENTRE CAD AUTOMATION")
print("Version 0.1")
print("--------------------------------")
print("CAD drawing successfully generated.")
print(f"Room length: {room_length} m")
print(f"Room width: {room_width} m")
print(f"Floor area: {floor_area} m2")
print(f"Server racks: {rack_count}")
print(f"Rack footprint: {rack_footprint:.2f} m2")
print(f"Illustrative IT load: {total_it_load} kW")
print(f"Drawing saved to: {output_path}")
print("--------------------------------")