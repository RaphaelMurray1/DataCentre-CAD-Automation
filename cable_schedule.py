import csv

rack_count = 24
racks_per_row = 8

rack_width = 0.6
rack_depth = 1.2

rack_start_x = 1.0
rack_start_y = 1.0

aisle_clearance = 1.2

trunk_x = 6.5
trunk_y = 8.0

room_length = 20

rows = []

# Generate rack-row cable trays

for row in range(3):

    tray_y = rack_start_y + (
        row * (rack_depth + aisle_clearance)
    ) + rack_depth + 0.15

    rows.append({
        "Route ID": f"TRAY-{row + 1}",
        "Route Type": "Horizontal rack-row tray",
        "Rack Group": f"R{row * 8 + 1:02d}-R{row * 8 + 8:02d}",
        "Approximate length (m)": 5.5
    })

    # Individual rack drops

    for column in range(racks_per_row):

        rack_number = row * 8 + column + 1

        rows.append({
            "Route ID": f"DROP-{rack_number:02d}",
            "Route Type": "Individual rack drop",
            "Rack Group": f"R{rack_number:02d}",
            "Approximate length (m)": 0.15
        })

# Main vertical riser

first_tray_y = (
    rack_start_y + rack_depth + 0.15
)

rows.append({
    "Route ID": "RISER-01",
    "Route Type": "Main vertical cable riser",
    "Rack Group": "All rack rows",
    "Approximate length (m)": abs(trunk_y - first_tray_y)
})

# Main distribution route

rows.append({
    "Route ID": "MAIN-01",
    "Route Type": "Main distribution tray",
    "Rack Group": "Electrical distribution",
    "Approximate length (m)": abs((room_length - 1) - trunk_x)
})

# Export schedule

with open(
    "cable_schedule.csv",
    "w",
    newline=""
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "Route ID",
            "Route Type",
            "Rack Group",
            "Approximate length (m)"
        ]
    )

    writer.writeheader()
    writer.writerows(rows)

total_length = sum(
    float(row["Approximate length (m)"])
    for row in rows
)

print("CABLE ROUTING SCHEDULE")
print("------------------------------")
print(f"Total schedule entries: {len(rows)}")
print(f"Total conceptual route length: {total_length:.2f} m")
print("Schedule successfully generated.")
print("Saved: cable_schedule.csv")