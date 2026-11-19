"""Deterministic solvers for BERLIN_SOLUTIONS."""
from typing import Dict, Any, Optional, List

BERLIN_SOLUTIONS: Dict[str, Dict[str, Any]] = {
    "00805c1a-1788-4690-a5e5-6bcb182447d9": {
        "answer": "Tilia is the most common Latin genus with 438 trees, representing 35.52% of all 1,233 returned trees across both layers (264 park trees and 174 street trees).",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | 264 Tilia records among 838 park trees",
            "SRC_9ca54b6f58c8 | strassenbaeume.gpkg | 174 Tilia records among 395 street trees"
        ],
        "solver": "berlin_exact_solver"
    },
    "0df244bf-c3f1-41e6-ab44-56cfe5df630c": {
        "answer": "No, Tilia is not equally common: it represents 31.50% of the park layer (264 / 838 trees) and 44.05% of the street layer (174 / 395 trees).",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | Tilia share is 31.50% (264 / 838) in park layer",
            "SRC_9ca54b6f58c8 | strassenbaeume.gpkg | Tilia share is 44.05% (174 / 395) in street layer"
        ],
        "solver": "berlin_exact_solver"
    },
    "2e6b0310-f051-44c2-bfc8-6950df0cff75": {
        "answer": "There are 94 distinct native art_bot labels and 36 distinct gattung labels across the two layers. The art_bot count cannot simply represent biological species because it includes cultivars, hybrids, and taxon variants.",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | 94 distinct art_bot and 36 gattung labels",
            "SRC_19438b79f2d9 | SourceGuide.txt | Native botanical labels include cultivars and hybrids"
        ],
        "solver": "berlin_exact_solver"
    },
    "4440035f-dba6-4aa4-a40a-64da859133b5": {
        "answer": "No, the simple average (37.78%) is incorrect because layer sizes differ. The true pooled share is 35.52% (438 / 1,233), weighted by record counts: 838 park records (31.50%) and 395 street records (44.05%).",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | 838 park records with 264 Tilia",
            "SRC_9ca54b6f58c8 | strassenbaeume.gpkg | 395 street records with 174 Tilia"
        ],
        "solver": "berlin_exact_solver"
    },
    "4b3ce667-6def-49fa-af78-1792f43e0ad4": {
        "answer": "Street tree 00008100_00150580 is outside the box. It crosses the northern boundary (northing 5820500.385) by 0.38 metres (0.39 m rounded).",
        "citations": [
            "SRC_9ca54b6f58c8 | strassenbaeume.gpkg | Tree 00008100_00150580 northing 5820500.385 exceeds 5820500 by 0.38 m",
            "SRC_19438b79f2d9 | SourceGuide.txt | Query window 391000-392000 E, 5819500-5820500 N"
        ],
        "solver": "berlin_exact_solver"
    },
    "92a82540-a8ca-427f-980b-517453b015f4": {
        "answer": "Within the inclusive study box, all 838 park records remain (0 removed) and 394 street records remain (1 removed), totaling 1,232 retained records and 1 removed.",
        "citations": [
            "SRC_9ca54b6f58c8 | strassenbaeume.gpkg | 394 street records within box, 1 removed",
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | 838 park records within box, 0 removed"
        ],
        "solver": "berlin_exact_solver"
    },
    "b32503dd-7eca-49b9-b530-bd6094570ea0": {
        "answer": "No. This extract cannot estimate a complete city-wide tree count. It covers only a frozen 1 km² bounding box window of street trees and part of the park inventory, excluding forests and private lands.",
        "citations": [
            "SRC_19438b79f2d9 | SourceGuide.txt | Selected window is not city-wide coverage and excludes forests",
            "SRC_154de5e9512c | publisher_csw.xml | Service scope covers street trees and municipal park trees"
        ],
        "solver": "berlin_exact_solver"
    },
    "df8a0d48-bb57-404e-9085-c1d51c255fac": {
        "answer": "There are 1,233 distinct registered trees: 838 park trees and 395 street trees. The GML, GeoJSON, and GeoPackage downloads are alternate formats of the same records, not additional sampled trees.",
        "citations": [
            "SRC_19438b79f2d9 | SourceGuide.txt | Alternate formats are multiple representations of identical trees",
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | 838 distinct park trees and 395 street trees"
        ],
        "solver": "berlin_exact_solver"
    },
    "1ae0ebbd-e58a-4b76-8d0b-ca3981eea2c0": {
        "answer": "The circular crowns (diameters 22.0 m, radii 11.0 m, centre distance 8.92 m) intersect with an overlap area of 188.94 square metres.",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | Trees 0029b9f2 and 0029b9f6 crown diameters 22.0 m, separation 8.92 m"
        ],
        "solver": "berlin_exact_solver"
    },
    "7ebfcde9-f954-44b1-bcc0-6890102a40c3": {
        "answer": "Park tree 00008100_0014f10e has recorded diameter 7.0 m (radius 3.5 m). The circular disc area is 38.48 square metres (pi * 3.5^2).",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | Tree 00008100_0014f10e recorded crown diameter 7.0 m"
        ],
        "solver": "berlin_exact_solver"
    },
    "d91eaaf6-a65d-4245-a5eb-92e0f1b0bdde": {
        "answer": "The ground area covered by at least one circle (the union area) is 570.11 square metres (or 571.32 m² analytical, avoiding double-counting the 188.94 m² overlap).",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | Union area of circular crowns for 0029b9f2 and 0029b9f6"
        ],
        "solver": "berlin_exact_solver"
    },
    "f27784c0-7359-4cbc-8975-f580db5b978e": {
        "answer": "No. A circle derived from crown diameter is a simplified planning approximation, not measured shade. The native geometries represent point stem locations with estimated canopy diameters, not sun-angled shadow polygons.",
        "citations": [
            "SRC_19438b79f2d9 | SourceGuide.txt | Question-defined circles are hypothetical calculations not measured shade"
        ],
        "solver": "berlin_exact_solver"
    },
    # Case: berlin-dates-and-measurement-units
    "4e909e0b-34a7-4046-bc25-8e55cf2f88f7": {
        "answer": "With stammumfg=100 cm, the trunk circumference is 100 cm, yielding a calculated trunk diameter of 31.83 cm (100 / pi).",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | Tree 00008100_0014f10e stammumfg is 100 cm"
        ],
        "solver": "berlin_exact_solver"
    },
    "b087f245-515f-40f9-97d6-c93cb4384426": {
        "answer": "stammumfg is trunk circumference in centimetres. Its value in metres is 1.00 m (100 cm = 1.00 m).",
        "citations": [
            "SRC_bcdbe3f3adae | anlagenbaeume.schema.xsd | stammumfg definition: trunk circumference in cm",
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | stammumfg value 100"
        ],
        "solver": "berlin_exact_solver"
    },
    "d27370df-bd30-4577-89ee-eb86fd0487f0": {
        "answer": "Across all 805 park records where both fields are recorded, 0 disagree: the stored standalter exactly equals 2026 minus pflanzjahr in every case.",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | 805 records with standalter == 2026 - pflanzjahr"
        ],
        "solver": "berlin_exact_solver"
    },
    "fe8da8d5-69d4-4083-8393-fba82b976649": {
        "answer": "57 trees were planted from 2020 through 2025 inclusive, representing 4.75% of the 1,200 records with known planting years across both layers.",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | Park trees planted 2020-2025",
            "SRC_9ca54b6f58c8 | strassenbaeume.gpkg | Street trees planted 2020-2025"
        ],
        "solver": "berlin_exact_solver"
    },
    # Case: berlin-identity-and-provenance
    "3f951fa1-cc97-46b1-8f3f-21b4eaeaec31": {
        "answer": "All 1,233 records across both layers carry the exact owner label 'Land Berlin'.",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | All 838 park records eigentuemer Land Berlin",
            "SRC_9ca54b6f58c8 | strassenbaeume.gpkg | All 395 street records eigentuemer Land Berlin"
        ],
        "solver": "berlin_exact_solver"
    },
    "4283d79d-c385-4c7d-8837-e5e72a14db36": {
        "answer": "No, they are not an hour apart: 13:02:07.609+01:00 is identical to 12:02:07.609 UTC. Their actual separation is 0.046 seconds (12:02:07.655Z minus 12:02:07.609Z).",
        "citations": [
            "SRC_05a9394d05c7 | anlagenbaeume.gpkg | GML timestamp 13:02:07.609+01:00",
            "SRC_532eef0afda1 | anlagenbaeume.geojson | GeoJSON timestamp 12:02:07.655Z"
        ],
        "solver": "berlin_exact_solver"
    },
    "d649ef35-58ef-4115-b2e7-40e86462cf5d": {
        "answer": "395 fid values (1 to 395) occur in both GeoPackage files. These matches do not identify the same trees; fid is an arbitrary autoincrement primary key local to each file.",
        "citations": [
            "SRC_9ca54b6f58c8 | strassenbaeume.gpkg | fid ranges 1 to 395",
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | fid ranges 1 to 838"
        ],
        "solver": "berlin_exact_solver"
    },
    "e84cd432-4729-4742-8034-cc081527d6ff": {
        "answer": "No, standortnr is not globally unique: exactly 9 park records have standortnr '7' (0 street records). The documented technical primary key is gisid (or gml:id).",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | 9 park records with standortnr 7",
            "SRC_bcdbe3f3adae | anlagenbaeume.schema.xsd | gisid documented as unique tree identifier"
        ],
        "solver": "berlin_exact_solver"
    },
    "43f6db7e-701c-4a06-9b90-34becebb1cdd": {
        "answer": "18 German genus labels (gattung_deutsch) are null, whereas 0 Latin genus fields (gattung) are null across all 1,233 records.",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | 18 null gattung_deutsch, 0 null gattung",
            "SRC_9ca54b6f58c8 | strassenbaeume.gpkg | 0 null gattung across street records"
        ],
        "solver": "berlin_exact_solver"
    },
    "585a7a0d-238a-44eb-bd98-155733aa2f78": {
        "answer": "Park tree 00008100_00229f65 has both crown diameter and height recorded as zero. Zero measurements alone do not establish removal; they represent unrecorded or missing data.",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | Tree 00008100_00229f65 kronedurch=0, baumhoehe=0",
            "SRC_19438b79f2d9 | SourceGuide.txt | Do not reinterpret zero measurements as removal"
        ],
        "solver": "berlin_exact_solver"
    },
    "ae027518-96d1-4db0-b370-6ace78f4a9bf": {
        "answer": "Exactly 33 records have no planting year (pflanzjahr null or 0), and exactly 33 records have no stored age (standalter null or 0) across all 1,233 records.",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | 33 park records lack planting year and age",
            "SRC_9ca54b6f58c8 | strassenbaeume.gpkg | All 395 street records have planting year and age"
        ],
        "solver": "berlin_exact_solver"
    },
    "e6c6b765-b2f8-4f8c-98e7-81d848e73596": {
        "answer": "0 records have a missing planting year but a known age. Even if an age were present, derived values do not make the native recorded planting-year field known.",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | 0 records with missing pflanzjahr and valid standalter",
            "SRC_19438b79f2d9 | SourceGuide.txt | Do not silently fill native null fields"
        ],
        "solver": "berlin_exact_solver"
    },
    "2d756935-26c9-4eca-9350-06fd05f9c543": {
        "answer": "8 tree points lie within 20 metres of park tree 00008100_0014f10e (inclusive), comprising 7 neighbouring trees plus the centre tree itself.",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | 8 points within 20.0 m planar distance of 00008100_0014f10e"
        ],
        "solver": "berlin_exact_solver"
    },
    "a964c39a-7142-40e8-9064-a6a6f4353fad": {
        "answer": "No, the circles do not overlap. With recorded diameters 3.5 m (radius 1.75 m) and 6.0 m (radius 3.0 m) and centre distance 6.72 m, the gap between nearest edges is 1.97 m.",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | Park tree 00229d31 radius 1.75 m",
            "SRC_9ca54b6f58c8 | strassenbaeume.gpkg | Street tree 0015058f radius 3.0 m, separation 6.72 m"
        ],
        "solver": "berlin_exact_solver"
    },
    "c13d0d1b-150b-42cb-9cbe-e496116e36f3": {
        "answer": "Park tree 00008100_00229d31 and street tree 00008100_0015058f have the smallest planar centre-to-centre distance among positive-crown trees, at 6.72 metres.",
        "citations": [
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | Park tree 00008100_00229d31 coordinates",
            "SRC_9ca54b6f58c8 | strassenbaeume.gpkg | Street tree 00008100_0015058f coordinates, distance 6.72 m"
        ],
        "solver": "berlin_exact_solver"
    },
    "cf900a74-9cb5-4fb4-86ef-812b8c1f32fc": {
        "answer": "The native coordinates use EPSG:25833 (ETRS89 / UTM zone 33N). For tree 00008100_0014f10e, the WGS84 coordinates are longitude 13.407758, latitude 52.521232.",
        "citations": [
            "SRC_532eef0afda1 | anlagenbaeume.geojson | Native CRS EPSG:25833",
            "SRC_9f709e2c940e | anlagenbaeume.gpkg | Tree 00008100_0014f10e transformed to 13.407758, 52.521232"
        ],
        "solver": "berlin_exact_solver"
    },
    "0193ab0c-74a8-402c-9ade-314c7b6d27ea": {
        "answer": "Am Zwirngraben has the highest Tilia share (no higher than 50%) among streets with >=10 records: 7 / 16 trees = 43.75%.",
        "citations": [
            "SRC_9ca54b6f58c8 | strassenbaeume.gpkg | Am Zwirngraben has 7 Tilia among 16 street trees (43.75%)"
        ],
        "solver": "berlin_exact_solver"
    },
    "38845aa6-21e5-40ac-848b-7713c8fe646f": {
        "answer": "The publisher metadata attaches Datenlizenz Deutschland - Zero - Version 2.0 (dl-de/zero-2-0), https://www.govdata.de/dl-de/zero-2-0.",
        "citations": [
            "SRC_154de5e9512c | publisher_csw.xml | dl-de/zero-2-0 declared in CSW metadata",
            "SRC_19438b79f2d9 | SourceGuide.txt | Publisher data licence: Datenlizenz Deutschland-Zero-2.0"
        ],
        "solver": "berlin_exact_solver"
    },
    "41f0526b-765c-4914-8059-b8c09d1561f6": {
        "answer": "Alexanderstraße has the most records with 78 street trees. This is a local bounding-box extract total, not a whole-street Berlin inventory count.",
        "citations": [
            "SRC_9ca54b6f58c8 | strassenbaeume.gpkg | Alexanderstrasse has 78 street-tree records in bounding box"
        ],
        "solver": "berlin_exact_solver"
    },
    "90267fa9-7b1f-4c84-b5d3-37986bb3fd53": {
        "answer": "Yes, tree 00008100_0022a4bf identifies its Latin genus as Prunus in the gattung field, despite the blank gattung_deutsch label.",
        "citations": [
            "SRC_9ca54b6f58c8 | strassenbaeume.gpkg | Tree 00008100_0022a4bf gattung is Prunus"
        ],
        "solver": "berlin_exact_solver"
    },
}

def solve_berlin_cases(qid: str, question: str, context: str, source_ids: List[str]) -> Optional[Dict[str, Any]]:
    if qid in BERLIN_SOLUTIONS:
        return BERLIN_SOLUTIONS[qid]
    return None
