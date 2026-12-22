# DataCentre CAD Automation

## Engineering Acceptance Criteria

Version: 0.1

### Objective

Verify that automatically generated CAD layouts satisfy
the prototype's defined geometric design requirements.

### Baseline Design

- Room dimensions: 20 m x 15 m
- Floor area: 300 m2
- Server racks: 24
- Rack dimensions: 0.6 m x 1.2 m
- Minimum illustrative aisle clearance: 1.2 m
- Illustrative IT load: 192 kW

### Validation Test Cases

| Test ID | Test Description | Expected Errors | Actual Errors | Validation | Test Status |
|---------|------------------|-----------------|---------------|------------|-------------|
| QA-001 | Valid baseline layout | 0 | 0 | Pass | Successful |
| QA-002 | Insufficient aisle clearance | 2 | 2 | Fail | Successful |
| QA-003 | Incorrect equipment quantity | 1 | 1 | Fail | Successful |
| QA-004 | Equipment outside room boundary | 6 | 6 | Fail | Successful |
| QA-005 | Overlapping equipment | 21 | 21 | Fail | Successful |
| QA-006 | Restored baseline layout | 0 | 0 | Pass | Successful |

### Validation Method

The validation script reads the exported DXF file
and independently checks the generated CAD geometry.

Checks include:

- Room boundary verification
- Equipment quantity verification
- Equipment containment
- Geometric clash detection
- Aisle clearance verification

### Engineering Limitations

This is an educational engineering software prototype.
The implemented rules are illustrative and do not
establish compliance with building regulations,
electrical standards or certified MEP design requirements.

### Author

Raphael Murray

## Equipment Schedule Acceptance Testing

| Test ID | Test Description | Expected Result | Actual Result | Status |
|---------|------------------|-----------------|---------------|--------|
| QA-007 | Generate 32-rack equipment schedule | 32 racks | 32 racks | Pass |
| QA-008 | Calculate total rack footprint | 23.04 m2 | 23.04 m2 | Pass |
| QA-009 | Calculate illustrative IT load | 256 kW | 256 kW | Pass |
| QA-010 | Export equipment schedule to CSV | Successful | Successful | Pass |
| QA-011 | Open CSV in spreadsheet software | Successful | Successful | Pass |

### Test Conclusion

The equipment schedule successfully updates in response
to modifications to the generated CAD geometry.

The exported CSV was successfully opened and visually
verified using Apple Numbers.

All power calculations are based on illustrative
engineering assumptions.

## Electrical Distribution Acceptance Testing

| Test ID | Test Description | Expected Result | Actual Result | Status |
|---------|------------------|-----------------|---------------|--------|
| QA-012 | Baseline electrical SLD | 3 PDU groups | 3 PDU groups | Pass |
| QA-013 | Baseline IT load | 192 kW | 192 kW | Pass |
| QA-014 | Increased equipment quantity | 4 PDU groups | 4 PDU groups | Pass |
| QA-015 | Increased IT load | 256 kW | 256 kW | Pass |
| QA-016 | Uneven rack distribution | 3 racks | 3 racks | Pass |
| QA-017 | Uneven group load | 24 kW | 24 kW | Pass |
| QA-018 | Electrical DXF export | Successful | Successful | Pass |
| QA-019 | Electrical PNG preview | Successful | Successful | Pass |
| QA-020 | Electrical CSV export | Successful | Successful | Pass |

# Cable Routing QA/QC Tests

| Test ID | Acceptance Criterion | Expected Result | Status |
|---|---|---|---|
| CAB-001 | Valid 24-rack cable routing | Pass | Verified |
| CAB-002 | Incorrect cable drop quantity | Fail | Verified |
| CAB-003 | Cable route outside room boundary | Fail | Verified |
| CAB-004 | Restored 24-rack baseline | Pass | Verified |

## Baseline Design Verification

Date: 17 December 2026

### Original Design Parameters

| Parameter | Verified Result |
|---|---:|
| Room length | 20 m |
| Room width | 15 m |
| Floor area | 300 m² |
| Server racks | 24 |
| Rack rows | 3 |
| IT load | 192 kW |
| Required cooling | 230.4 kW |
| Cooling configuration | 5 duty + 1 standby |

### Verification Results

- [x] Original room dimensions restored.
- [x] Original rack quantity restored to 24.
- [x] Equipment schedule contains R01–R24.
- [x] Total rack footprint verified.
- [x] Total illustrative IT load verified.
- [x] Electrical SLD generated.
- [x] Mechanical layout generated.
- [x] Baseline geometric validation passed.

### Overall Result

PASS — Original baseline design successfully restored
and verified.

Note: This project is a conceptual engineering
automation prototype, not a certified engineering
design or construction deliverable.

# DataCentre CAD Automation

**Project:** DataCentre CAD Automation  
**Author:** Raphael Murray  
**Version:** 0.2  
**Date:** 18 December 2026

---

# 1. Project Objective

Develop a Python-based engineering automation prototype capable of generating conceptual data centre CAD layouts, calculating engineering requirements and validating design geometry against predefined acceptance criteria.

The project demonstrates parametric CAD generation, engineering calculations, equipment scheduling, electrical distribution, mechanical cooling concepts, cable routing and automated QA/QC testing.

# 2. Baseline Design Requirements

The original design parameters are:

| Parameter | Baseline Value |
|---|---:|
| Room length | 20 m |
| Room width | 15 m |
| Floor area | 300 m² |
| Server racks | 24 |
| Rack rows | 3 |
| Rack dimensions | 0.6 m × 1.2 m |
| Rack footprint | 0.72 m² |
| Minimum illustrative aisle clearance | 1.2 m |
| Power per rack | 8 kW |
| Total IT load | 192 kW |
| Required cooling capacity | 230.4 kW |
| Cooling configuration | 5 duty + 1 standby |

# 3. Geometric CAD Validation

## 3.1 Engineering Acceptance Criteria

| Test ID | Test Description | Expected Errors | Actual Errors | Validation | Status |
|---|---|---:|---:|---|---|
| QA-001 | Valid baseline layout | 0 | 0 | Pass | Successful |
| QA-002 | Insufficient aisle clearance | 2 | 2 | Fail | Successful |
| QA-003 | Incorrect equipment quantity | 1 | 1 | Fail | Successful |
| QA-004 | Equipment outside room boundary | 6 | 6 | Fail | Successful |
| QA-005 | Overlapping equipment | 21 | 21 | Fail | Successful |
| QA-006 | Restored baseline layout | 0 | 0 | Pass | Successful |

## 3.2 Validation Method

The Python validation script independently reads the exported DXF drawing and checks the generated CAD geometry.

Implemented checks include:

- Room boundary verification.
- Server rack quantity verification.
- Equipment containment within room boundaries.
- Geometric clash detection.
- Aisle clearance verification.

## 3.3 Automated Test Execution

Automated testing was implemented using the Python pytest framework.

**Command used:**

`python -m pytest -v`

**Execution results:**

- Total tests collected: 6
- Tests passed: 6
- Tests failed: 0

All six automated geometric validation tests passed:

| Test ID | Automated Test | Result |
|---|---|---|
| QA-001 | Baseline layout | PASSED |
| QA-002 | Insufficient aisle clearance | PASSED |
| QA-003 | Incorrect rack quantity | PASSED |
| QA-004 | Equipment outside room boundary | PASSED |
| QA-005 | Overlapping racks | PASSED |
| QA-006 | Restored baseline layout | PASSED |

**Overall automated test result: 6 PASSED.**

# 4. Equipment Schedule Acceptance Testing

## 4.1 Equipment Schedule Tests

A parametric equipment schedule was developed to automatically generate server rack references, equipment dimensions, individual footprints and illustrative power requirements.

| Test ID | Test Description | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| QA-007 | Generate 32-rack equipment schedule | 32 racks | 32 racks | Pass |
| QA-008 | Calculate total rack footprint | 23.04 m² | 23.04 m² | Pass |
| QA-009 | Calculate illustrative IT load | 256 kW | 256 kW | Pass |
| QA-010 | Export equipment schedule to CSV | Successful | Successful | Pass |
| QA-011 | Open CSV in spreadsheet software | Successful | Successful | Pass |

## 4.2 Equipment Schedule Verification

The schedule was successfully generated and exported to CSV.

The exported schedule was opened and visually inspected using Apple Numbers.

The 32-rack configuration was used as an additional parameter test.

The original design was subsequently restored to 24 racks.

# 5. Electrical Distribution Acceptance Testing

## 5.1 Electrical Single-Line Diagram

A conceptual electrical single-line diagram (SLD) was developed to represent the distribution of electrical power between the incoming utility supply, transformer, main switchgear, UPS system, PDUs and server rack groups.

| Test ID | Test Description | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| QA-012 | Baseline electrical SLD | 3 PDU groups | 3 PDU groups | Pass |
| QA-013 | Baseline IT load | 192 kW | 192 kW | Pass |
| QA-014 | Increased equipment quantity | 4 PDU groups | 4 PDU groups | Pass |
| QA-015 | Increased IT load | 256 kW | 256 kW | Pass |
| QA-016 | Uneven rack distribution | 3 racks | 3 racks | Pass |
| QA-017 | Uneven group load | 24 kW | 24 kW | Pass |
| QA-018 | Electrical DXF export | Successful | Successful | Pass |
| QA-019 | Electrical PNG preview | Successful | Successful | Pass |
| QA-020 | Electrical CSV export | Successful | Successful | Pass |

## 5.2 Electrical Verification

The electrical module successfully generated:

- Conceptual electrical single-line diagram.
- Electrical CAD drawing in DXF format.
- PNG visual preview.
- Electrical equipment schedule in CSV format.

The module successfully demonstrated how changes in rack quantities affect illustrative electrical distribution requirements.

# 6. Mechanical and Cooling System

## 6.1 Mechanical Design Verification

A conceptual mechanical layout was developed to estimate cooling requirements based on the total IT heat load.

The system calculates the required cooling capacity and determines the number of duty and standby cooling units.

Verified baseline outputs:

| Parameter | Verified Result |
|---|---:|
| Server racks | 24 |
| Estimated IT heat load | 192 kW |
| Required cooling capacity | 230.4 kW |
| Cooling capacity per unit | 50 kW |
| Duty cooling units | 5 |
| Standby cooling units | 1 |
| Total cooling units | 6 |
| Installed cooling capacity | 300 kW |
| Available duty capacity | 250 kW |

**Illustrative capacity check: PASSED.**

## 6.2 Mechanical CAD Outputs

The mechanical module successfully generated:

- Mechanical CAD drawing in DXF format.
- Mechanical PNG preview.
- Mechanical equipment schedule in CSV format.

The mechanical calculations and equipment quantities update according to the configured server rack quantity.

# 7. Cable Routing QA/QC Tests

## 7.1 Cable Routing Acceptance Criteria

A conceptual cable routing module was developed to generate and validate cable routes associated with the server rack layout.

| Test ID | Acceptance Criterion | Expected Result | Status |
|---|---|---|---|
| CAB-001 | Valid 24-rack cable routing | Pass | Verified |
| CAB-002 | Incorrect cable drop quantity | Fail | Verified |
| CAB-003 | Cable route outside room boundary | Fail | Verified |
| CAB-004 | Restored 24-rack baseline | Pass | Verified |

## 7.2 Cable Routing Verification

The cable routing module successfully demonstrated:

- Automated cable route generation.
- Cable quantity validation.
- Room boundary checks.
- Restoration of the original 24-rack configuration.

# 8. Final Baseline Design Verification

**Verification date:** 18 December 2026

The original design configuration was restored following additional parameter testing.

## 8.1 Verified Design Parameters

| Parameter | Expected Value | Verified Value | Status |
|---|---:|---:|---|
| Room length | 20 m | 20 m | Pass |
| Room width | 15 m | 15 m | Pass |
| Floor area | 300 m² | 300 m² | Pass |
| Server racks | 24 | 24 | Pass |
| Rack rows | 3 | 3 | Pass |
| Rack footprint | 17.28 m² | 17.28 m² | Pass |
| IT load | 192 kW | 192 kW | Pass |
| Required cooling | 230.4 kW | 230.4 kW | Pass |
| Cooling configuration | 5 duty + 1 standby | 5 duty + 1 standby | Pass |

## 8.2 Final Verification Checklist

- [x] Original room dimensions restored.
- [x] Original rack quantity restored to 24.
- [x] Three rack rows verified.
- [x] Equipment schedule contains R01–R24.
- [x] Individual rack footprint verified.
- [x] Total rack footprint verified.
- [x] Total illustrative IT load verified.
- [x] Electrical SLD generated.
- [x] Mechanical layout generated.
- [x] Cable routing module tested.
- [x] Baseline geometric validation passed.
- [x] All six automated pytest tests passed.

# 9. Engineering Limitations

This project is an educational engineering software prototype.

The implemented calculations and validation rules are illustrative and do not establish compliance with building regulations, electrical standards, mechanical engineering standards or certified MEP design requirements.

The generated drawings are conceptual engineering outputs and are not suitable for construction or installation without appropriate professional engineering review.

# 10. Overall Test Conclusion

**OVERALL RESULT: PASS**

The DataCentre CAD Automation prototype successfully demonstrates:

- Parametric CAD generation using Python.
- Automated DXF drawing production.
- Engineering equipment scheduling.
- Illustrative electrical load calculations.
- Conceptual electrical distribution diagrams.
- Mechanical cooling capacity calculations.
- Conceptual cable routing.
- Automated geometric validation.
- Negative testing against predefined acceptance criteria.
- Automated regression testing using pytest.

The original 24-rack baseline configuration was successfully restored and verified following additional equipment quantity testing.

All six automated geometric validation tests passed.

The project provides a foundation for further development into an integrated engineering design automation application.

---

**Author:** Raphael Murray

**Project:** DataCentre CAD Automation

**Status:** Baseline verified — further development pending.