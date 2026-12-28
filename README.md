# DataCentre CAD Automation

**A Python-based engineering automation prototype for conceptual data centre design, CAD generation and automated engineering QA/QC.**

## Project Overview

DataCentre CAD Automation is a software engineering project developed to explore how Python can automate elements of civil, structural and MEP engineering workflows.

The application generates conceptual data centre layouts, engineering drawings, equipment schedules and supporting calculations from a defined set of design parameters.

The project combines parametric CAD generation, engineering calculations, automated geometric validation and an interactive Streamlit dashboard.

The objective is to demonstrate how engineering design processes can become more consistent, repeatable and efficient through software automation.

## Key Features

### 1. Parametric CAD Generation
- Automated data centre room layout generation.
- Server rack positioning and arrangement.
- DXF drawing export.
- Automated drawing previews.

### 2. Engineering Equipment Scheduling
- Automated server rack identification.
- Equipment quantity calculations.
- Rack footprint calculations.
- Illustrative IT power calculations.
- CSV schedule generation.

### 3. Electrical Engineering Automation
- Electrical single-line diagram generation.
- Power distribution group calculations.
- Rack load allocation.
- Electrical equipment scheduling.
- DXF and PNG exports.

### 4. Mechanical Engineering Automation
- Cooling demand calculations.
- Cooling equipment configuration.
- Mechanical layout generation.
- Mechanical equipment scheduling.
- DXF and PNG exports.

### 5. Automated Cable Routing
- Conceptual cable route generation.
- Cable routing validation.
- Cable schedule generation.
- CAD drawing and preview exports.

### 6. Engineering QA/QC
- Automated room boundary verification.
- Equipment quantity validation.
- Equipment containment checks.
- Geometric clash detection.
- Minimum aisle clearance verification.
- Automated regression testing using pytest.

### 7. Interactive Engineering Application
- Streamlit dashboard.
- One-click project generation.
- Engineering drawing previews.
- Accessible equipment schedules.
- Execution logs.

## Baseline Engineering Design

The verified baseline configuration uses the following illustrative design parameters.

| Parameter | Design Value |
|---|---:|
| Room length | 20 m |
| Room width | 15 m |
| Total floor area | 300 m² |
| Server racks | 24 |
| Rack rows | 3 |
| Rack dimensions | 0.6 m × 1.2 m |
| Individual rack footprint | 0.72 m² |
| Total rack footprint | 17.28 m² |
| Illustrative IT load | 192 kW |
| Required cooling capacity | 230.4 kW |
| Cooling configuration | 5 duty + 1 standby |

### Engineering Calculation Assumptions

- Illustrative rack power: 8 kW per rack.
- Illustrative cooling allowance: 120% of IT load.
- Cooling calculations are based on conceptual engineering assumptions.
- All calculated values are intended for demonstration rather than certified design.

## Portfolio Evidence

The following screenshots demonstrate the application's generated outputs and validation results.

### 1. Interactive Streamlit Dashboard

![Streamlit dashboard](portfolio_evidence/01-dashboard.png)

### 2. General Data Centre Layout

![General layout](portfolio_evidence/02-general-layout.png)

### 3. Electrical Single-Line Diagram

![Electrical SLD](portfolio_evidence/03-electrical-sld.png)

### 4. Mechanical Cooling Layout

![Mechanical layout](portfolio_evidence/04-mechanical-layout.png)

### 5. Automated Cable Routing

![Cable routing](portfolio_evidence/05-cable-routing.png)

### 6. Automated Engineering Testing

![Automated tests](portfolio_evidence/06-automated-tests.png)

## Technologies Used

| Technology | Application |
|---|---|
| Python | Engineering automation and calculations |
| Streamlit | Interactive application |
| ezdxf | CAD drawing generation |
| Matplotlib | Drawing visualisation |
| NumPy | Numerical operations |
| pytest | Automated testing |
| Git | Version control |
| GitHub | Source code and portfolio publication |

## Project Structure

The main project modules include:

- `app.py` — Interactive application.
- `generator.py` — Main CAD generation.
- `preview.py` — Drawing previews.
- `validation.py` — Geometric validation.
- `test_validation.py` — Automated regression tests.
- `schedule.py` — Equipment scheduling.
- `electrical.py` — Electrical design automation.
- `mechanical.py` — Mechanical design automation.
- `cable_routing.py` — Cable routing generation.
- `cable_validation.py` — Cable routing validation.
- `cable_schedule.py` — Cable scheduling.
- `TESTING.md` — Engineering acceptance testing.
- `portfolio_evidence/` — Project screenshots.

## Installation and Running

Clone the repository and navigate into the project directory.

Install the required Python packages:

`python -m pip install -r requirements.txt`

Launch the interactive application:

`python -m streamlit run app.py`

Open the local application at:

`http://localhost:8501`

## Automated Testing

Run the automated regression test suite:

`python -m pytest -v`

The geometric validation suite contains six test cases covering:

- Baseline design validation.
- Insufficient aisle clearance.
- Incorrect equipment quantity.
- Equipment outside room boundaries.
- Overlapping equipment.
- Restored baseline configuration.

All six automated geometric regression tests successfully passed during project verification.

Additional engineering acceptance tests are documented in `TESTING.md`.

## Engineering Limitations

This project is an educational engineering software prototype.

Generated CAD drawings, equipment schedules and engineering calculations are conceptual outputs based on illustrative assumptions.

The application does not establish compliance with building regulations, electrical standards, fire safety requirements or certified MEP design specifications.

Professional engineering review and appropriate verification would be required before any real-world implementation.

## Future Development

Potential areas for further development include:

- More advanced parametric design controls.
- Automated design optimisation.
- BIM and Revit interoperability.
- Integration with engineering databases.
- Advanced MEP coordination.
- AI-assisted CAD generation and design workflows.
- More comprehensive engineering validation.

## Author

**Raphael Murray**

Civil Engineering | Digital Engineering | CAD Automation | Python

GitHub: [RaphaelMurray1](https://github.com/RaphaelMurray1)