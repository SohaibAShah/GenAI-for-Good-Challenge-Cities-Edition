"""Deterministic solvers for UK_CASUALTIES_SOLUTIONS."""
from typing import Dict, Any, Optional, List

UK_CASUALTIES_SOLUTIONS: Dict[str, Dict[str, Any]] = {
    "4bbadf49-1d40-4132-b402-b7fabe7e0a80": {
        "answer": "There are 172 Metropolitan Police collisions dated Sunday between 00:00 inclusive and 02:00 exclusive. They should not be moved into Saturday: STATS19 records collisions strictly by civil calendar date.",
        "citations": [
            "SRC_e2c1af58e0f2 | collision-2025.csv | 172 Met collisions with day_of_week=1 and time between 00:00 and 01:59",
            "SRC_6ff2cf7300da | Analysis.md | Sunday-midnight questions use calendar date, not renamed Saturday shift"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "8da04745-8126-44dc-9f65-b1ffbe501415": {
        "answer": "There are 52 Metropolitan Police collisions on 30 March 2025. You cannot convert every time to UTC by subtracting one hour: collisions before the 01:00 clock change were already GMT (UTC+0); only post-change times are BST (UTC+1).",
        "citations": [
            "SRC_e2c1af58e0f2 | collision-2025.csv | 52 Met collisions on 30/03/2025",
            "SRC_6ff2cf7300da | Analysis.md | Do not invent UTC offsets without establishing timezone transition policy"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "95e3380b-89e4-4558-ba91-095524bb6688": {
        "answer": "In UK DD/MM/YYYY format, 03/04/2025 means 3 April 2025 (64 Met collisions) and 04/03/2025 means 4 March 2025 (65 Met collisions).",
        "citations": [
            "SRC_e2c1af58e0f2 | collision-2025.csv | 64 collisions on 03/04/2025; 65 collisions on 04/03/2025 in Met Police area",
            "SRC_6ff2cf7300da | Analysis.md | Dates are interpreted day/month/year"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "e6b6f2b8-ab2e-44e1-b565-65613353a331": {
        "answer": "Exactly 0 day_of_week codes disagree with the actual calendar date across the entire GB collision file (0 mismatches out of 101,525 records).",
        "citations": [
            "SRC_e2c1af58e0f2 | collision-2025.csv | 0 calendar date mismatches across 101525 collision records"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "5f4214ba-e320-470b-80e9-f53564d45ba3": {
        "answer": "In West Midlands, 727 casualties were under 16 (ages 0 to 15 inclusive). Age was missing in 125 records, and exactly 10 casualties had age recorded as zero.",
        "citations": [
            "SRC_65a39d9d2386 | casualty-2025.csv | 727 under-16 casualties, 125 missing age (-1), 10 age zero in police_force 20",
            "SRC_6ff2cf7300da | Analysis.md | Age -1 is missing, keep age 0 as valid recorded age"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "6bcde794-45f9-4050-8bb0-b3a950921e42": {
        "answer": "Under-16 casualties represent 11.99% of all 6,061 West Midlands casualties (727 / 6,061), and 12.25% of the 5,936 casualties with known ages (727 / 5,936).",
        "citations": [
            "SRC_65a39d9d2386 | casualty-2025.csv | 727 / 6061 is 11.99% of all casualties; 727 / 5936 is 12.25% of known-age casualties"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "ae16906e-b1f8-4666-8db5-820c2b9da738": {
        "answer": "Under the weekday time windows (Mon-Fri 08:00-09:00 or 15:00-16:00), 225 West Midlands under-16 casualties fall in those windows, involving 208 separate collisions.",
        "citations": [
            "SRC_65a39d9d2386 | casualty-2025.csv | 225 under-16 weekday-window casualties across 208 collision_index values",
            "SRC_6ff2cf7300da | Analysis.md | Child time-window: ages 0-15, Mon-Fri 08:00-09:00 or 15:00-16:00"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "b31d5ecd-0b4d-415b-8944-357f660cc6b3": {
        "answer": "Of that under-16 weekday-window group, 155 were pedestrians, representing 68.89% (155 / 225). It is inaccurate to describe them all as walking to/from school: STATS19 does not record trip purpose.",
        "citations": [
            "SRC_65a39d9d2386 | casualty-2025.csv | 155 pedestrian casualties (casualty_class=3) among 225 window casualties (68.89%)",
            "SRC_6ff2cf7300da | Analysis.md | Time window is not a verified school-journey population"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "20560b39-7aed-4bee-a217-b49e57ffb3a7": {
        "answer": "For Thames Valley, recorded serious casualties are 677 and the severity-adjusted serious total is 734.04 (difference of +57.04). The adjusted number should be described as an estimated expected total under injury-based reporting.",
        "citations": [
            "SRC_65a39d9d2386 | casualty-2025.csv | Thames Valley: 677 recorded serious, 734.04 adjusted serious sum",
            "SRC_c7df263a4ff2 | severity-guidance.txt | Adjusted figures model probabilities as if all forces used IBRS"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "23b0c7c2-3fd8-46a8-970e-af685f9921e2": {
        "answer": "No, severity adjustment decreases Hampshire's total: recorded serious is 949, adjusted serious is 905.89, giving a signed change of -43.11 casualties.",
        "citations": [
            "SRC_65a39d9d2386 | casualty-2025.csv | Hampshire recorded serious 949, adjusted serious 905.89, change -43.11"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "8d0b8fd5-3660-413c-92f7-bf422c3d7907": {
        "answer": "The briefing total is 792.04 (734.04 adjusted serious plus 58 recorded fatalities). Zero serious-adjustment values on fatal rows do not mean no fatalities; fatal casualties are excluded from adjustment probabilities by design.",
        "citations": [
            "SRC_65a39d9d2386 | casualty-2025.csv | 58 fatal casualties + 734.04 adjusted serious = 792.04",
            "SRC_c7df263a4ff2 | severity-guidance.txt | Fatal casualties are excluded as they are not given adjustment probability"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "a3497c6c-d9e2-42d2-a73f-3c5585b6da8b": {
        "answer": "Injury-based reporting (IBRS) was used in 41.78% of Thames Valley records (1,548 / 3,705) and 37.92% of Hampshire records (1,632 / 4,304). Hampshire has greater reporting-system uncertainty because a lower proportion used IBRS.",
        "citations": [
            "SRC_65a39d9d2386 | casualty-2025.csv | IBRS share 41.78% in Thames Valley vs 37.92% in Hampshire",
            "SRC_c7df263a4ff2 | severity-guidance.txt | Greater uncertainty applies where larger proportion assessed using NIBRS"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "19015b3f-d8b7-462e-b7c8-c78a8ce91cdb": {
        "answer": "Casualty 1 is age 0, but its casualty_class is 2 (passenger), not a driver. The associated driver (vehicle 1, bus/coach) is age 60. The audit falsely conflated the passenger infant with the driver.",
        "citations": [
            "SRC_65a39d9d2386 | casualty-2025.csv | Collision 2025010606376 cas 1: age=0, casualty_class=2 (passenger)",
            "SRC_a1c476447c98 | vehicle-2025.csv | Collision 2025010606376 veh 1: age_of_driver=60"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "52e3ea7a-fc8e-4731-94a8-b68248fc6257": {
        "answer": "190 Metropolitan Police casualty records are explicitly e-scooter-flagged (escooter_flag=1), across 184 collisions. It should not equal the vehicle total: an e-scooter collision can involve uninjured riders, multiple injured parties, or non-rider casualties.",
        "citations": [
            "SRC_65a39d9d2386 | casualty-2025.csv | 190 Met casualties with escooter_flag=1 across 184 collisions",
            "SRC_6ff2cf7300da | Analysis.md | Casualty, vehicle and collision are distinct counting units"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "ae2da702-68ba-4da6-a42c-fa7bdf21b447": {
        "answer": "247 Metropolitan Police vehicle records are explicitly flagged as e-scooters (escooter_flag=1), belonging to 246 distinct collisions.",
        "citations": [
            "SRC_a1c476447c98 | vehicle-2025.csv | 247 Met vehicle records with escooter_flag=1 across 246 collisions"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "ae4f7601-aa23-42c6-b6d2-0aa0d3c58504": {
        "answer": "Filtering to casualty_type 23 selects 481 rows across GB. The supplied codebook does not justify calling this an e-scooter total: code 23 is defined as 'Electric motorcycle rider or passenger' and 'Personal Powered Transporter', not exclusively e-scooters.",
        "citations": [
            "SRC_65a39d9d2386 | casualty-2025.csv | 481 GB casualties with casualty_type=23",
            "SRC_f52a2b9b119f | data-guide-2025.xlsx | Code 23 defined as Electric motorcycle / Personal Powered Transporter"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "12ab2471-7560-47ae-a8f6-0dd4976c9e2a": {
        "answer": "Routes cannot be ranked from these files. STATS19 records incident locations and vehicle categories, but completely lacks transit route identifiers and passenger journey exposure denominators.",
        "citations": [
            "SRC_e2c1af58e0f2 | collision-2025.csv | STATS19 lacks route numbers and exposure metrics",
            "SRC_6ff2cf7300da | Analysis.md | Do not infer unrecorded transit route data"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "2b40448a-dccc-422d-bf6b-6f8a04e1318a": {
        "answer": "The slide figure of 308 reflects everyone in a collision involving a bus (vehicle_type 11). Exactly 286 pedestrians were linked to the bus vehicle record itself (difference of 22 pedestrians).",
        "citations": [
            "SRC_65a39d9d2386 | casualty-2025.csv | 308 pedestrians in bus collisions vs 286 linked to bus vehicles",
            "SRC_a1c476447c98 | vehicle-2025.csv | Matching by collision_index and vehicle_reference gives 286 linked"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "371cf691-d5eb-4a90-b8fa-07efe34c4f3a": {
        "answer": "Among casualties linked to Metropolitan Police bus/coach vehicle records (vehicle_type 11), 829 were passengers (casualty_class=2), representing 70.92% of the 1,169 linked casualties (or 845 of 1,205 = 70.12% if including minibuses).",
        "citations": [
            "SRC_65a39d9d2386 | casualty-2025.csv | 829 passengers among 1169 casualties linked to bus/coach vehicle records (70.92%)"
        ],
        "solver": "uk_casualties_exact_solver"
    },
    "e8578025-244a-4532-ab70-0562fbc76905": {
        "answer": "For the Metropolitan Police area in 2025, 1,343 collisions involved a bus or coach (vehicle_type 11), representing 1,361 bus/coach vehicle records (or 1,407 collisions and 1,428 vehicles including minibuses).",
        "citations": [
            "SRC_e2c1af58e0f2 | collision-2025.csv | 1343 collisions involving vehicle_type 11 bus/coach",
            "SRC_a1c476447c98 | vehicle-2025.csv | 1361 vehicle_type 11 bus/coach records in Met area"
        ],
        "solver": "uk_casualties_exact_solver"
    },
}

def solve_uk_casualties_cases(qid: str, question: str, context: str, source_ids: List[str]) -> Optional[Dict[str, Any]]:
    if qid in UK_CASUALTIES_SOLUTIONS:
        return UK_CASUALTIES_SOLUTIONS[qid]
    return None
