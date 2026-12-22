import ezdxf
from validation import validate_drawing


def create_test_drawing(
    path,
    rack_count=24,
    aisle_clearance=1.2,
    outside=False,
    overlap=False
):

    doc = ezdxf.new("R2010")

    doc.layers.new("ROOM")
    doc.layers.new("RACKS")

    msp = doc.modelspace()

    # Create room boundary
    msp.add_lwpolyline(
        [(0, 0), (20, 0), (20, 15), (0, 15)],
        close=True,
        dxfattribs={"layer": "ROOM"}
    )

    # Generate server racks
    for i in range(rack_count):

        row = i // 8
        col = i % 8

        x = 1 + col * 0.6
        y = 1 + row * (1.2 + aisle_clearance)

        # Introduce boundary error
        if outside and i == 0:
            x = 20.1

        # Introduce overlapping rack
        if overlap and i == 1:
            x = 1.2

        msp.add_lwpolyline(
            [
                (x, y),
                (x + 0.6, y),
                (x + 0.6, y + 1.2),
                (x, y + 1.2)
            ],
            close=True,
            dxfattribs={"layer": "RACKS"}
        )

    doc.saveas(path)

    return path


# QA-001: Valid baseline layout
def test_qa001_baseline(tmp_path):

    drawing = create_test_drawing(
        tmp_path / "baseline.dxf"
    )

    result = validate_drawing(drawing)

    assert result["detected_racks"] == 24
    assert result["errors"] == []


# QA-002: Insufficient aisle clearance
def test_qa002_aisle_clearance(tmp_path):

    drawing = create_test_drawing(
        tmp_path / "aisle.dxf",
        aisle_clearance=0.8
    )

    result = validate_drawing(drawing)

    assert any(
        "Insufficient aisle clearance" in error
        for error in result["errors"]
    )


# QA-003: Incorrect equipment quantity
def test_qa003_rack_quantity(tmp_path):

    drawing = create_test_drawing(
        tmp_path / "quantity.dxf",
        rack_count=23
    )

    result = validate_drawing(drawing)

    assert any(
        "Expected 24 racks, found 23" in error
        for error in result["errors"]
    )


# QA-004: Equipment outside room boundary
def test_qa004_room_boundary(tmp_path):

    drawing = create_test_drawing(
        tmp_path / "boundary.dxf",
        outside=True
    )

    result = validate_drawing(drawing)

    assert any(
        "outside the room" in error
        for error in result["errors"]
    )


# QA-005: Overlapping equipment
def test_qa005_overlapping_racks(tmp_path):

    drawing = create_test_drawing(
        tmp_path / "overlap.dxf",
        overlap=True
    )

    result = validate_drawing(drawing)

    assert any(
        "overlaps Rack" in error
        for error in result["errors"]
    )


# QA-006: Restored baseline layout
def test_qa006_restored_baseline(tmp_path):

    drawing = create_test_drawing(
        tmp_path / "restored.dxf"
    )

    result = validate_drawing(drawing)

    assert result["detected_racks"] == 24
    assert result["errors"] == []
