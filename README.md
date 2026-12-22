
# DataCentre CAD Automation

A Python-based engineering automation prototype for conceptual data centre design.

## Project Overview

DataCentre CAD Automation is a software engineering project designed to demonstrate how Python can automate engineering design workflows.

The application combines parametric CAD generation, engineering calculations, automated equipment scheduling and geometric quality assurance.

It also includes an interactive Streamlit dashboard for generating and reviewing engineering outputs.

## Key Features

- Parametric data centre CAD generation
- Automated DXF drawing export
- Equipment scheduling
- Automated geometric validation
- Engineering acceptance testing
- Electrical single-line diagram generation
- Mechanical cooling calculations
- Cable routing generation
- Automated CSV equipment schedules
- Interactive Streamlit dashboard
- Automated regression testing using pytest

## Baseline Engineering Design

| Parameter | Value |
|---|---:|
| Room length | 20 m |
| Room width | 15 m |
| Floor area | 300 m2 |
| Server racks | 24 |
| Rack rows | 3 |
| Illustrative IT load | 192 kW |
| Required cooling | 230.4 kW |
| Cooling configuration | 5 duty + 1 standby |

## Technologies Used

- Python
- Streamlit
- ezdxf
- Matplotlib
- NumPy
- pytest
- Git
- GitHub

## Project Outputs

The application generates:

1. General arrangement CAD drawings
2. Electrical single-line diagrams
3. Mechanical cooling layouts
4. Cable routing drawings
5. Equipment schedules
6. Electrical schedules
7. Mechanical schedules
8. Cable schedules
9. Automated QA/QC reports

## Running the Application

Install the required dependencies:

    python -m pip install -r requirements.txt

Launch the application:

    streamlit run app.py

## Automated Testing

Run the automated regression tests:

    python -m pytest -v

## Engineering Limitations

This project is an educational engineering automation prototype.

All engineering calculations, cooling assumptions and geometric validation rules are illustrative.

Generated drawings are not certified engineering deliverables and must not be used for construction without appropriate professional engineering review.

## Author

Raphael Murray
