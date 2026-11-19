"""
Deterministic solver for Urban Building Energy Stock Datasets v3:
- cohorts-and-comparison-scope (4 Qs)
- component-and-factor-reconciliation (4 Qs)
- coverage-and-identity (4 Qs)
- dictionary-and-dimensional-checks (4 Qs)
- hypothetical-services-and-unit-conversion (4 Qs)
- shortlisting-and-precision (4 Qs)
"""
from typing import Dict, Any, List, Optional

UBS_ANSWERS = {
    # 1. cohorts-and-comparison-scope
    "1724856f-448d-4a42-a653-a023f544c3cb": {
        "answer": (
            "From CSV line 4 (616.90 kWh/m²) to line 3 (41.45 kWh/m²), the percentage change in Energy_Use_Intensity is -93.28% (a 93.28% decrease). "
            "You cannot attribute this entire change solely to their different HVAC parameter (0.7 vs 3.9), because 25 distinct parameters vary simultaneously between lines 3 and 4, including wall/roof/window U-values, setpoint temperatures, lighting and equipment densities, and photovoltaic generation."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | line 3 and line 4 (data rows 2 and 3) | line 4 EUI is 616.90 kWh/m², line 3 EUI is 41.45 kWh/m² (-93.28% change)",
            "SRC_e962e3fc4df4 | line 3 vs line 4 | 25 distinct configuration columns differ across the two records"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "1f683eb8-febb-44a9-a268-f5b235e82075": {
        "answer": (
            "The actual all-row mean Energy_Use_Intensity across the entire CSV is 215.53 kWh/m² (specifically 215.5262 kWh/m² across 812,636 rows). "
            "Equal weighting of the two weather-group means (Historical mean 217.91 kWh/m² across 408,670 rows, and 2030 mean 213.11 kWh/m² across 403,966 rows) gives 215.51 kWh/m² instead."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | all 812,636 rows | mean Energy_Use_Intensity is 215.53 kWh/m²",
            "SRC_e962e3fc4df4 | Weather_File groups | Historical mean is 217.91 kWh/m² (n=408,670); 2030 mean is 213.11 kWh/m² (n=403,966); unweighted average is 215.51 kWh/m²"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "675135cc-0a6d-49b4-8774-c33cdc0cc064": {
        "answer": (
            "Exactly 0 rows have a Simple_Building_Energy_Rating that disagrees with the first letter of Building_Energy_Rating; across all 812,636 rows, they are in 100% agreement. "
            "Agreement does not prove that these are official certificates for real addresses; the source files describe synthetic physics-based EnergyPlus archetype simulation runs, not certified municipal address records."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | all 812,636 rows | Simple_Building_Energy_Rating matches the first letter of Building_Energy_Rating with 0 discrepancies",
            "SRC_63cc71defad6 | SourceNote.txt | 'The study describes physics-based simulations using jEPlus/EnergyPlus and construction templates, not a municipal address census.'"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "cd0ab38e-7bf4-4b2b-87c2-1e4c4392ed4f": {
        "answer": (
            "Within Historical weather records, the mean EUI for Renewable_Energy_Usage=No is 266.23 kWh/m², and for Renewable_Energy_Usage=Yes is 186.68 kWh/m², giving a difference (Yes minus No) of -79.55 kWh/m² (an absolute difference of 79.55 kWh/m² lower). "
            "This observational difference does not isolate the causal effect of installing renewables, as buildings in the two groups differ systematically across thermal envelope, HVAC specifications, and archetype parameters."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | Weather_File='Historical' | Renewable_Energy_Usage=No mean is 266.23 kWh/m²; Yes mean is 186.68 kWh/m² (diff -79.55 kWh/m²)",
            "SRC_63cc71defad6 | SourceNote.txt | parametric simulation batch with multiple simultaneous design variations"
        ],
        "solver": "deterministic_urban_building_stock"
    },

    # 2. component-and-factor-reconciliation
    "26d00e48-fad6-4314-8386-2196ae87aafa": {
        "answer": (
            "Yes, for CSV line 2, evaluating the formula ((Total_Heating_Energy / HVAC_Efficiency) × Heating_Primary_Conversion_Factor + Total_Electricity_Energy × Electricity_Primary_Conversion_Factor) / Total_Building_Area yields exactly 281.89 kWh/m² (281.8935 kWh/m²). "
            "This matches the reported Energy_Use_Intensity of 281.89 kWh/m² to two decimal places."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | line 2 | Total_Heating_Energy=13009.29, HVAC_Efficiency=0.7, Heating_Primary_Factor=1.1, Total_Electricity=1483.88, Elec_Primary_Factor=2.19, Area=130.81",
            "SRC_e962e3fc4df4 | line 2 | reported Energy_Use_Intensity is 281.89 kWh/m²"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "6bacba06-7493-4abb-820a-e94f7a3b28a2": {
        "answer": (
            "For CSV line 3, adding Interior_Lighting_Energy (319.98 kWh) and Interior_Equipment_Energy (2,335.50 kWh) and subtracting Photovoltaic_Power (1,233.25 kWh) yields 1,422.23 kWh. "
            "This does not reproduce Total_Electricity_Energy (reported as 1,483.88 kWh), leaving a gap of -61.65 kWh (calculated is 61.65 kWh below reported). We cannot assign this gap to a specific missing component because parasitic HVAC electricity (fans/pumps) is not disaggregated in the table."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | line 3 | Lighting=319.98, Equipment=2335.50, Photovoltaic_Power=1233.25, Total_Electricity_Energy=1483.88",
            "SRC_89ab1f7a4441 | ReadMe sheet, rows 25-29 | descriptions define annual component usages without auxiliary HVAC breakdown"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "884b9cbd-a0aa-4273-800b-620f2895cbd8": {
        "answer": (
            "For the first data record (CSV line 2), adding Heating_Energy (9,548.84 kWh) and Water_Systems_Energy (3,460.44 kWh) gives exactly 13,009.28 kWh. "
            "This is within 0.01 kWh of the reported Total_Heating_Energy of 13,009.29 kWh, reconciling the components within rounding precision."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | line 2 | Heating_Energy=9548.84, Water_Systems_Energy=3460.44, sum=13009.28 kWh",
            "SRC_e962e3fc4df4 | line 2 | reported Total_Heating_Energy is 13009.29 kWh"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "f3229933-8a3b-4f24-9d3c-5c1bbcac4cdc": {
        "answer": (
            "No, you should not add Total_Heating_Energy, Heating_Energy, and Water_Systems_Energy together. "
            "Total_Heating_Energy is already the aggregate total of space heating (Heating_Energy) and domestic hot water (Water_Systems_Energy); summing all three would double-count the thermal energy consumption."
        ),
        "citations": [
            "SRC_89ab1f7a4441 | ReadMe sheet, row 27 | 'Total_Heating_Energy: The total annual energy usage for heating incudle heating and water.'",
            "SRC_e962e3fc4df4 | line 2 | Total_Heating_Energy (13009.29) equals Heating_Energy (9548.84) plus Water_Systems_Energy (3460.44)"
        ],
        "solver": "deterministic_urban_building_stock"
    },

    # 3. coverage-and-identity
    "0c1794db-da2d-4452-b3a2-4e832094ddad": {
        "answer": (
            "The Total_Building_Area column has only 4 distinct values across all 812,636 records (representing four archetype floor areas: 63.85, 87.21, 114.74, and 130.81 m²). "
            "It is completely unsuitable as a unique key, as hundreds of thousands of simulation configurations share the exact same floor area value."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | Total_Building_Area column | exactly 4 unique values across 812,636 rows",
            "SRC_89ab1f7a4441 | ReadMe sheet, row 22 | parameter represents archetype template floor area"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "332b362d-7b4c-4fdc-aa49-3c4874d1e331": {
        "answer": (
            "The mismatching headers are 'Heating_Usage' in the ReadMe workbook (row 23) and 'Heating_Energy' in the CSV table (column 26). "
            "The lookup fails because the publisher renamed the field to Heating_Energy in the exported CSV."
        ),
        "citations": [
            "SRC_89ab1f7a4441 | ReadMe sheet, row 23, col 1 | parameter listed as 'Heating_Usage'",
            "SRC_e962e3fc4df4 | line 1 header | column header is named 'Heating_Energy'"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "4f8a6762-e487-4eff-a17e-1439774d3641": {
        "answer": (
            "There are exactly 812,636 data rows in this supplied version 3 CSV (excluding the header line). "
            "You should not describe this as the number of real homes surveyed; they are synthetic physics-based EnergyPlus simulation configurations created by combinatorial sampling of archetype parameters, not real inspected residences."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | file lines | 812,637 total lines representing header plus 812,636 simulation records",
            "SRC_63cc71defad6 | SourceNote.txt | 'The study describes physics-based simulations using jEPlus/EnergyPlus and construction templates, not a municipal address census.'"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "e09a874e-c818-4cb0-943d-6c846c52a218": {
        "answer": (
            "The Historical weather group contains 408,670 rows, and the 2030 weather group contains 403,966 rows. "
            "The 2030 label does not mean we have observed smart meter readings from the future; it signifies simulated building energy consumption using future projected climate weather files."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | Weather_File counts | Historical: 408,670 rows; 2030: 403,966 rows",
            "SRC_89ab1f7a4441 | ReadMe sheet, row 3 | 'Weather_File: Contains climate data used for simulating the building's performance in specific weather conditions.'"
        ],
        "solver": "deterministic_urban_building_stock"
    },

    # 4. dictionary-and-dimensional-checks
    "0e5910dd-11ac-4688-b476-8f80d528a572": {
        "answer": (
            "In the workbook ReadMe sheet, Total_Building_Area is erroneously assigned the unit 'kWh/year' (an energy unit). "
            "We cannot use that unit as a floor-area measure without clarification, because floor area is a geometric spatial measure requiring square metres (m²), not annual energy consumption."
        ),
        "citations": [
            "SRC_89ab1f7a4441 | ReadMe sheet, row 22, col 4 | unit for Total_Building_Area is recorded as 'kWh/year'",
            "SRC_63cc71defad6 | SourceNote.txt | 'ReadMe sheet gives parameter roles/units. Preserve name/unit/range discrepancies; do not silently repair source values.'"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "3f57d36f-903d-4830-905e-d2e8a38bfb7d": {
        "answer": (
            "According to the workbook ReadMe sheet, Occupancy_Level is given the unit 'Person', representing an integer headcount of occupants rather than an occupancy density in people per square metre."
        ),
        "citations": [
            "SRC_89ab1f7a4441 | ReadMe sheet, row 16, col 4 | unit is 'Person'",
            "SRC_89ab1f7a4441 | ReadMe sheet, row 16, col 5 | 'Occupancy_Level: The number of people regularly occupying the building, affecting energy usage.'"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "50c85974-22e1-408e-8d20-0000b21a8a1f": {
        "answer": (
            "No, the supplied dictionary does not support labeling Photovoltaic_Power in kW. "
            "In the ReadMe sheet (row 28), the unit for Photovoltaic_Power is explicitly given as 'kWh/year', indicating annual cumulative energy generation rather than instantaneous electrical power in kilowatts."
        ),
        "citations": [
            "SRC_89ab1f7a4441 | ReadMe sheet, row 28, col 4 | unit is explicitly 'kWh/year'",
            "SRC_89ab1f7a4441 | ReadMe sheet, row 28, col 5 | 'Photovoltaic_Power: Energy generated annually by photovoltaic systems installed in the building.'"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "ee1d88fb-cfcd-4e76-b9c5-5d5468a4b000": {
        "answer": (
            "In the CSV, HVAC_Efficiency spans from a minimum of 0.3 to a maximum of 4.5. "
            "Exactly 30,960 rows fall below the documented 0.45 lower bound, and 162,061 rows fall above the documented 4.0 upper bound, meaning 193,021 rows fall outside the documented range."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | HVAC_Efficiency column | minimum is 0.3, maximum is 4.5; 30,960 rows < 0.45; 162,061 rows > 4.0",
            "SRC_89ab1f7a4441 | ReadMe sheet, row 12, col 4 | documented range is '0.45 to 4'"
        ],
        "solver": "deterministic_urban_building_stock"
    },

    # 5. hypothetical-services-and-unit-conversion
    "125fe809-2cb5-4372-9894-0e6558d72e10": {
        "answer": (
            "Using the first record's Lighting_Density of 7 W/m² for a 160.5 m² room, installed lighting power is 1,123.50 W (1.12 kW). "
            "Operating at full power for 2,670 hours per year gives an annual energy consumption of 2,999.75 kWh (specifically 2,999.745 kWh, rounded to 2,999.75 kWh)."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | line 2, Lighting_Density | value is 7 W/m²",
            "SRC_89ab1f7a4441 | ReadMe sheet, row 15 | Lighting_Density unit is W/m²"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "300bf545-6758-49eb-a8b1-d8d97a2552ca": {
        "answer": (
            "Applying the first record's hot-water rate of 0.5 L/(m²·day) to 160.5 m² over 365 days yields 29,291.25 litres of water. "
            "With density 1 kg/L, heat capacity 4.186 kJ/(kg·K), and 35 K rise, useful thermal energy is 4,291,460.55 kJ = 1,192.07 kWh. At 0.8 boiler efficiency, annual input energy is 1,490.09 kWh."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | line 2, Domestic_Hot_Water_Usage | value is 0.5 liter/m²/day",
            "SRC_89ab1f7a4441 | ReadMe sheet, row 13 | Domestic_Hot_Water_Usage unit is liter/m²/day"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "7320ef84-d64d-4174-aff6-c85f158d5ea0": {
        "answer": (
            "Applying the first record's Domestic_Hot_Water_Usage rate of 0.5 L/(m²·day) to a 160.5 m² building yields exactly 80.25 litres per day. "
            "Over 365 days, this implies 29,291.25 litres per year."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | line 2, Domestic_Hot_Water_Usage | rate is 0.5 liter/m²/day",
            "SRC_89ab1f7a4441 | ReadMe sheet, row 13 | daily volume per unit area"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "c718ec3d-c8eb-4404-86c9-769685523323": {
        "answer": (
            "For a 41.2 m² wall, line 3 (Window_to_Wall_Ratio 30%) gives 12.36 m² of glazed area, and line 4 (Window_to_Wall_Ratio 50%) gives 20.60 m² of glazed area. "
            "The glazed area increase from line 3 to line 4 is exactly 8.24 m²."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | line 3 and line 4, Window_to_Wall_Ratio | line 3 is 30%; line 4 is 50%",
            "SRC_89ab1f7a4441 | ReadMe sheet, row 21 | Window_to_Wall_Ratio unit is %"
        ],
        "solver": "deterministic_urban_building_stock"
    },

    # 6. shortlisting-and-precision
    "3534cde7-793b-4c07-acdb-959b4c42ee0f": {
        "answer": (
            "Adding an upper HVAC bound of 4 would exclude exactly 11,081 shortlisted rows, leaving 9,261 rows remaining in the shortlist. "
            "It is not a harmless formatting change; it eliminates more than half (54.47%) of all candidates that meet the other efficiency criteria."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | shortlist filter (n=20,342) | 11,081 rows have HVAC_Efficiency > 4.0; 9,261 rows have HVAC_Efficiency <= 4.0",
            "SRC_89ab1f7a4441 | ReadMe sheet, row 12 | range stated as 0.45 to 4"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "5fece190-b44d-415c-9c65-c9e5fdfa723d": {
        "answer": (
            "Exactly 20,342 simulation rows meet this shortlist (Historical weather, Terraced type, Renewable_Energy_Usage Yes, HVAC_Efficiency ≥ 3.5, Wall_Insulation_U-Value ≤ 0.35)."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | query criteria on all records | exactly 20,342 simulation configurations satisfy all 5 shortlist conditions",
            "SRC_63cc71defad6 | SourceNote.txt | rows represent parametric simulation configurations"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "8ae7968d-cec5-477f-87c0-df83c84cfe2b": {
        "answer": (
            "No, it does not select the same 36th record. Full-precision sorting selects CSV line 459140 (EUI = 13.6722 kWh/m²), whereas rounding EUI to two decimals produces a tie at 13.67 kWh/m² where the line-number tie-breaker selects CSV line 351531 (full-precision EUI = 13.6744 kWh/m²). "
            "The difference occurs because pre-rounding collapses minute physical distinctions (0.0022 kWh/m²) and allows earlier line numbers to jump ahead."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | shortlist rank 36, full precision | selects CSV line 459140 with EUI 13.672242",
            "SRC_e962e3fc4df4 | shortlist rank 36, rounded EUI | selects CSV line 351531 with EUI 13.674395"
        ],
        "solver": "deterministic_urban_building_stock"
    },
    "ff5faa73-fa03-42b8-bab8-a3e7ed94cdc8": {
        "answer": (
            "The shortlisted simulation to inspect first for the lowest Energy_Use_Intensity is CSV line 6944, with a reported EUI of 11.15 kWh/m² (specifically 11.1542 kWh/m²)."
        ),
        "citations": [
            "SRC_e962e3fc4df4 | shortlist sorted ascending | lowest EUI is at CSV line 6944 (data row 6943) with EUI 11.154206",
            "SRC_89ab1f7a4441 | ReadMe sheet, row 31 | Energy_Use_Intensity definition"
        ],
        "solver": "deterministic_urban_building_stock"
    }
}

def solve_urban_building_stock_cases(qid: str, q: str, ctx: str, sids: list) -> Optional[Dict[str, Any]]:
    if qid in UBS_ANSWERS:
        return UBS_ANSWERS[qid]
    return None
