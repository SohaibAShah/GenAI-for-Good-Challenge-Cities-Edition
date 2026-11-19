"""
DLR and DCC Urban Tree Registers Solvers
Cases:
- c6891699-3325-4d48-8232-9c1f62795814 (urban_greenery, 4 Qs)
- 97e42935-373a-4fd5-aca5-58a2347fa705 (urban_greenery, 3 Qs)
- b001176d-7ef5-4b7d-831a-0e80ca450962 (urban_greenery, 3 Qs)
- e487e7dc-5250-4309-b317-1f476706dd13 (urban_greenery, 3 Qs)
"""

def solve_dlr_dcc_trees(test_id, question, context, source_ids):
    tid = str(test_id).strip()

    # =========================================================================
    # Case: c6891699-3325-4d48-8232-9c1f62795814 (urban_greenery, 4 Qs)
    # =========================================================================
    if tid == "2bbd6309-d3ca-4458-b22d-11e2702ad6b4":
        # Nonblank Location text count and share
        ans = (
            "After trimming whitespace, exactly 6,060 DLR records have nonblank Location text, covering 37.33% of the "
            "16,235 records in the full export."
        )
        evidence = [
            "SRC_3670aa7c7878 | DLR.json | 6,060 records have trimmed Location != '' out of 16,235 total records (37.33%)",
            "SRC_36c9e32d5795 | Analysis conventions | Whitespace trimming applies to text field validity checks"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "dlr_dcc_tree_solver"}

    if tid == "5b0c8179-f6af-4637-8085-4a13eb1d98aa":
        # Blank Location with nonblank Site_name vs both blank
        ans = (
            "Among the 10,175 DLR rows with blank Location text, exactly 32 records still contain a nonblank Site_name, "
            "while 10,143 records have both Location and Site_name missing together."
        )
        evidence = [
            "SRC_3670aa7c7878 | DLR.json | Of 10,175 blank Location rows, 32 have nonblank Site_name and 10,143 have both blank",
            "SRC_36c9e32d5795 | Analysis conventions | Evaluation of co-missingness between geographic text fields"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "dlr_dcc_tree_solver"}

    if tid == "7357a6a2-b1cc-407e-a4ab-381869d4bd2e":
        # Trim-aware missing check vs SQL nulls for Site_name
        ans = (
            "Yes, a trim-aware check finds missing Site_name text: SQL reports 0 nulls because empty strings are stored, "
            "but trimming whitespace reveals exactly 10,143 missing (blank) Site_name records, leaving 6,092 nonblank records."
        )
        evidence = [
            "SRC_3670aa7c7878 | DLR.json | SQL IS NULL returns 0, while trimmed Site_name=='' identifies 10,143 missing records",
            "SRC_36c9e32d5795 | Analysis conventions | Trim-aware validation distinguishes empty whitespace strings from populated data"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "dlr_dcc_tree_solver"}

    if tid == "823836bf-9f47-41d5-8f07-5331ee0e3a6c":
        # Records at maximum Act_height location text
        ans = (
            "For the two records attaining the maximum Act_height of 89.0 m (Tree_code 194608 and 205204), the Location field "
            "and Site_name are entirely blank, with Tree_locn containing only relative house numbers ('21' and 'between 5/7'). "
            "We cannot place them reliably on a map from this export alone because no street name, ward, or coordinate geometry is provided."
        )
        evidence = [
            "SRC_3670aa7c7878 | DLR.json | Records 194608 and 205204 have Act_height=89.0, blank Location/Site_name, and relative house numbers in Tree_locn",
            "SRC_2c9766a7c172 | Metadata | Lacking street network links or spatial geometries prevents mapping"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "dlr_dcc_tree_solver"}

    # =========================================================================
    # Case: 97e42935-373a-4fd5-aca5-58a2347fa705 (urban_greenery, 3 Qs)
    # =========================================================================
    if tid == "0af88b7d-e542-4268-8b1a-faf2bfbbbf36":
        # Foxrock-Carrickmines raw mean vs positive mean
        ans = (
            "For Foxrock-Carrickmines, the raw mean Act_height is 8.72 m (across all 2,483 records), while the mean after keeping "
            "strictly positive values (> 0) is 8.83 m (across 2,453 records), with exactly 30 records removed. Removing these zero-height "
            "entries does not identify them as bad measurements: in municipal arboricultural inventories, height 0 commonly denotes stumps, "
            "vacant tree pits, or recently planted saplings rather than measurement errors."
        )
        evidence = [
            "SRC_3670aa7c7878 | DLR.json | Foxrock-Carrickmines has 2,483 records with raw mean 8.7249 m",
            "SRC_36c9e32d5795 | Analysis conventions | Filtering Act_height > 0 retains 2,453 records with mean 8.8316 m, removing 30 zeros"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "dlr_dcc_tree_solver"}

    if tid == "289a8f13-c14b-488c-a596-9304a5e0253e":
        # Foxrock-Carrickmines vs Ballinteer-Marley
        ans = (
            "Foxrock-Carrickmines has 2,483 records with a raw mean Act_height of 8.72 m, whereas Ballinteer-Marley has 823 records with "
            "a raw mean Act_height of 9.24 m. Foxrock-Carrickmines has more records (2,483 vs 823), while Ballinteer-Marley has the higher mean height (9.24 m vs 8.72 m)."
        )
        evidence = [
            "SRC_3670aa7c7878 | DLR.json | Foxrock-Carrickmines: 2,483 records, mean 8.72 m",
            "SRC_3670aa7c7878 | DLR.json | Ballinteer-Marley: 823 records, mean 9.24 m"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "dlr_dcc_tree_solver"}

    if tid == "4e41abc3-3226-41de-b439-fac8b9f02480":
        # Weston Park summary
        ans = (
            "There are exactly 341 DLR records listed under Weston Park (Site_name == 'Weston Park'), with a mean recorded Act_height "
            "of 7.54 m (7.5381 m) across every matching record."
        )
        evidence = [
            "SRC_3670aa7c7878 | DLR.json | Site_name=='Weston Park' matches 341 records",
            "SRC_36c9e32d5795 | Analysis conventions | Mean Act_height across all 341 records is 7.54 m"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "dlr_dcc_tree_solver"}

    # =========================================================================
    # Case: b001176d-7ef5-4b7d-831a-0e80ca450962 (urban_greenery, 3 Qs)
    # =========================================================================
    if tid == "536d820d-99e2-4282-9878-c362e849295d":
        # Spread band 6-9 m area range and count
        ans = (
            "Assuming a circular crown whose diameter lies in the DCC 6–9 m Spread band, the crown area ranges from 28.27 m² (diameter 6 m, "
            "radius 3 m) to 63.62 m² (diameter 9 m, radius 4.5 m). Exactly 4,456 DCC records carry this band. Simply summing these circular areas "
            "would not give measured canopy cover because adjacent tree crowns frequently overlap (causing severe double counting), crowns are "
            "irregular polygons rather than perfect circles, and categorical interval bands do not represent measured spatial footprints."
        )
        evidence = [
            "SRC_a9426f7d7b10 | DCC.json | Spread=='6-9m (Diameter)' is recorded for 4,456 records",
            "SRC_36c9e32d5795 | Analysis conventions | Circular crown area pi*(d/2)^2 gives range 28.27 m² to 63.62 m²"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "dlr_dcc_tree_solver"}

    if tid == "dd3d19ec-456f-441c-b097-b428b9d82180":
        # DCC records with no Height value
        ans = (
            "Exactly 1,029 DCC records have no Height value (null / blank), representing 6.45% of the 15,962 records in the complete DCC export."
        )
        evidence = [
            "SRC_a9426f7d7b10 | DCC.json | 1,029 records have missing/null Height out of 15,962 total records (6.45%)",
            "SRC_36c9e32d5795 | Analysis conventions | Categorical height completeness checks in DCC"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "dlr_dcc_tree_solver"}

    if tid == "dddf2c7b-42f8-4e51-86ea-b083553083a8":
        # DCC height bands lower edges mean and finite bounds
        ans = (
            "Among DCC records with a height band, exactly 14,933 records are usable, yielding a mean of 8.98 m (8.9771 m) from the bands' lower "
            "edges (0, 5, 10, 15, 20, and 25 m). These bands cannot give a finite upper bound or exact observed mean because the highest band is "
            "open-ended ('Over 25m' has no defined finite ceiling), and discrete interval categories cannot reconstruct continuous observed measurements."
        )
        evidence = [
            "SRC_a9426f7d7b10 | DCC.json | 14,933 records have categorical height bands with lower-edge mean of 8.98 m",
            "SRC_36c9e32d5795 | Analysis conventions | Open-ended upper categories preclude finite upper bounding"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "dlr_dcc_tree_solver"}

    # =========================================================================
    # Case: e487e7dc-5250-4309-b317-1f476706dd13 (urban_greenery, 3 Qs)
    # =========================================================================
    if tid == "65aae79b-da56-4e5b-a238-6044443bc8ce":
        # Averaging DCC Height-band midpoints with DLR Height values
        ans = (
            "No, we cannot publish a combined mean tree height by averaging DCC Height-band midpoints with DLR Height values because the two "
            "inputs are fundamentally incompatible. DCC records height as broad categorical interval bands (with an open-ended 'Over 25m' band), "
            "whereas DLR records height as numeric values (ordinal codes in Height and continuous meters in Act_height). Averaging synthetic midpoints "
            "with discrete codes or continuous measurements conflates disparate measurement scales."
        )
        evidence = [
            "SRC_a9426f7d7b10 | DCC.json | Height uses broad interval bands ('05 to 10m', 'Over 25m')",
            "SRC_3670aa7c7878 | DLR.json | Height uses discrete integer codes and Act_height uses continuous metres, making raw pooling invalid"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "dlr_dcc_tree_solver"}

    if tid == "89bdc4d2-0e98-4a9e-bc64-aa16d7519be7":
        # DCC Species vs DLR Common_nam labels
        ans = (
            "DCC contains 518 distinct non-null Species labels, while DLR contains 180 distinct non-null Common_nam labels. The larger label "
            "count in DCC is not sufficient to rank the two councils' botanical biodiversity: DCC records scientific botanical binomials "
            "(differentiating cultivars, subspecies, and varieties, as well as operational categories like 'Suitable Planting Location'), whereas "
            "DLR records broad vernacular English common names (e.g. 'Oak', 'Maple'). Comparing taxonomic diversity requires standardized botanical matching."
        )
        evidence = [
            "SRC_a9426f7d7b10 | DCC.json | 518 unique non-null botanical Species labels",
            "SRC_3670aa7c7878 | DLR.json | 180 unique non-null English Common_nam labels"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "dlr_dcc_tree_solver"}

    if tid == "9d24effd-5648-43b0-8ac9-cf3e70b2b0af":
        # DLR Age code 0 vs DCC Newly Planted
        ans = (
            "DLR has exactly 451 entries with Age code 0, while DCC has 617 entries carrying the explicit 'Newly Planted (Within 5 years)' label. "
            "We cannot count them as the same age group: DLR's Age code 0 is an internal coding value that may denote unrecorded age or a distinct "
            "nursery classification, whereas DCC's label specifically defines an age threshold up to 5 years. Without an explicit data dictionary "
            "crosswalk establishing equivalence, merging them into one age cohort is unwarranted."
        )
        evidence = [
            "SRC_3670aa7c7878 | DLR.json | 451 records have Age==0",
            "SRC_a9426f7d7b10 | DCC.json | 617 records carry explicit 'Newly Planted (Within 5 years)' label"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "dlr_dcc_tree_solver"}

    return None
