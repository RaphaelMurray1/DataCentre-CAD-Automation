# DataCentre CAD Automation
# Technical Project Documentation

**Author:** Raphael Murray

**Project:** DataCentre CAD Automation

**Version:** 0.2

**Category:** Engineering Automation / Digital Engineering / CAD Software

---

## 1. Introduction

DataCentre CAD Automation is a Python-based engineering software prototype developed to automate conceptual data centre design workflows.

The project explores how programming can be applied to engineering design processes to improve repeatability, reduce manual drafting activities and support automated engineering quality assurance.

The software combines parametric CAD generation, engineering calculations, equipment scheduling, electrical distribution concepts, mechanical cooling calculations and automated geometric validation.

An interactive Streamlit application provides a central interface for executing the project generation workflow and viewing its outputs.

## 2. Project Objectives

The primary objectives are:

- Automate conceptual data centre CAD generation.
- Generate equipment layouts from defined design parameters.
- Calculate illustrative equipment power requirements.
- Generate engineering equipment schedules.
- Produce conceptual electrical distribution drawings.
- Calculate mechanical cooling requirements.
- Generate conceptual cable routing layouts.
- Implement automated geometric validation.
- Provide an interactive engineering application.
- Demonstrate software testing and version control.

## 3. Software Architecture

The project consists of individual Python modules responsible for different engineering operations.

### 3.1 Application Interface

**File:** `app.py`

The Streamlit application provides the main user interface.

Responsibilities:

- Display project information.
- Present the verified baseline configuration.
- Execute the engineering generation scripts.
- Display generated drawing previews.
- Provide access to engineering schedules.
- Display execution logs.

### 3.2 CAD Generation

**File:** `generator.py`

Responsible for generating the conceptual data centre CAD layout.

Key operations:

- Define room boundaries.
- Position server racks.
- Generate CAD geometry.
- Export DXF drawings.

### 3.3 Drawing Visualisation

**File:** `preview.py`

Responsible for producing visual previews of generated CAD drawings.

### 3.4 Geometric Validation

**File:** `validation.py`

Provides independent geometric checks against the generated DXF drawing.

Implemented checks include:

- Room boundary verification.
- Server rack quantity verification.
- Equipment containment.
- Geometric overlap detection.
- Minimum aisle clearance verification.

### 3.5 Equipment Scheduling

**File:** `schedule.py`

Generates equipment schedules containing rack identifiers, equipment quantities, footprint calculations and illustrative power requirements.

### 3.6 Electrical Engineering

**File:** `electrical.py`

Generates a conceptual electrical single-line diagram and supporting equipment schedules.

The module demonstrates:

- Power distribution grouping.
- Rack load allocation.
- Illustrative electrical demand calculations.
- Electrical drawing exports.

### 3.7 Mechanical Engineering

**File:** `mechanical.py`

Generates conceptual mechanical cooling information.

The module calculates cooling demand from the illustrative IT load and produces supporting mechanical drawings and schedules.

### 3.8 Cable Routing

**Files:**
- `cable_routing.py`
- `cable_preview.py`
- `cable_validation.py`
- `cable_schedule.py`

These modules provide conceptual cable routing generation, visualisation, validation and scheduling.

## 4. Baseline Engineering Configuration

The application uses a verified 24-rack baseline configuration.

| Parameter | Value |
|---|---:|
| Room length | 20 m |
| Room width | 15 m |
| Floor area | 300 m² |
| Server racks | 24 |
| Rack rows | 3 |
| Rack dimensions | 0.6 × 1.2 m |
| Individual rack footprint | 0.72 m² |
| Total rack footprint | 17.28 m² |
| Illustrative IT load | 192 kW |
| Required cooling | 230.4 kW |
| Cooling configuration | 5 duty + 1 standby |

## 5. Engineering Calculations

### 5.1 Floor Area

Room floor area is calculated using:

Area = Length × Width

20 × 15 = 300 m²

### 5.2 Equipment Footprint

Individual rack footprint:

0.6 × 1.2 = 0.72 m²

Total rack footprint:

24 × 0.72 = 17.28 m²

### 5.3 Illustrative IT Load

The prototype assumes an illustrative power demand of 8 kW per server rack.

Total IT load:

24 × 8 = 192 kW

### 5.4 Cooling Requirement

The prototype applies a conceptual cooling allowance of 120% of the IT load.

Required cooling:

192 × 1.2 = 230.4 kW

The cooling configuration is represented as five duty units and one standby unit.

These calculations are illustrative and are not substitutes for detailed engineering design.

## 6. CAD Generation and File Outputs

The software generates engineering outputs in DXF, PNG and CSV formats.

### CAD Drawings

- `datacentre_layout.dxf`
- `datacentre_cable_layout.dxf`
- `electrical_sld.dxf`
- `mechanical_layout.dxf`

### Visual Previews

- `datacentre_preview.png`
- `datacentre_cable_preview.png`
- `electrical_sld.png`
- `mechanical_preview.png`

### Engineering Schedules

- `equipment_schedule.csv`
- `electrical_schedule.csv`
- `mechanical_schedule.csv`
- `cable_schedule.csv`

These outputs demonstrate how engineering drawings and supporting documentation can be generated from a common set of design assumptions.

## 7. Engineering Quality Assurance

The project incorporates automated geometric validation and regression testing.

The validation process checks generated CAD geometry against defined engineering acceptance criteria.

### Implemented Validation Criteria

1. Exactly one room boundary.
2. Correct server rack quantity.
3. Equipment contained within the room.
4. No overlapping server racks.
5. Minimum illustrative aisle clearance of 1.2 m.

### Automated Regression Testing

The `test_validation.py` module contains six regression tests.

| Test ID | Description |
|---|---|
| QA-001 | Valid baseline layout |
| QA-002 | Insufficient aisle clearance |
| QA-003 | Incorrect equipment quantity |
| QA-004 | Equipment outside room boundary |
| QA-005 | Overlapping equipment |
| QA-006 | Restored baseline layout |

All six automated regression tests successfully passed during verification.

The tests demonstrate that the validation system can identify deliberately introduced geometric problems and correctly recognise a restored baseline configuration.

Further acceptance testing is documented in `TESTING.md`.

## 8. Interactive Application Workflow

The Streamlit application provides a central execution interface.

The workflow is:

1. Launch the application.
2. Review the baseline engineering configuration.
3. Execute the complete project generation.
4. Generate the CAD layout.
5. Generate visual previews.
6. Execute geometric validation.
7. Generate equipment schedules.
8. Generate electrical outputs.
9. Generate mechanical outputs.
10. Generate cable routing outputs.
11. Review the generated drawings and schedules.

## 9. Technologies and Dependencies

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive application |
| ezdxf | CAD drawing generation |
| Matplotlib | Drawing visualisation |
| NumPy | Numerical operations |
| pytest | Automated regression testing |
| Git | Version control |
| GitHub | Source code publication |

## 10. Testing and Reproducibility

The project uses automated testing to verify implemented geometric validation behaviour.

To execute the regression tests:

    python -m pytest -v

To launch the application:

    streamlit run app.py

To regenerate the project outputs, use the application's generation interface.

Python dependencies are recorded in `requirements.txt`.

## 11. Engineering Limitations

This project is an educational engineering automation prototype.

The generated layouts, electrical diagrams, mechanical calculations and cable routing outputs are conceptual.

The software does not independently establish compliance with:

- Building regulations.
- Electrical installation standards.
- Fire safety requirements.
- Data centre operational standards.
- Certified mechanical or electrical design requirements.

Professional engineering review and detailed design verification would be necessary before real-world implementation.

## 12. Potential Future Development

Potential areas for further development include:

- Advanced parametric design controls.
- BIM and Revit interoperability.
- Automated design optimisation.
- More advanced MEP coordination.
- Database integration.
- AI-assisted CAD generation.
- Automated checking of AI-generated engineering outputs.
- More comprehensive engineering design validation.

## 13. Conclusion

DataCentre CAD Automation demonstrates the application of Python programming to conceptual engineering design and documentation workflows.

The project combines CAD automation, engineering calculations, automated quality assurance, equipment scheduling and interactive software development.

It provides a practical demonstration of how software engineering techniques can support digital engineering workflows and the development of more automated design tools.

---

**Author:** Raphael Murray

**Project Repository:** https://github.com/RaphaelMurray1/DataCentre-CAD-Automation