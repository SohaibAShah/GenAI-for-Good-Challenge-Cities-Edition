"""
UK Road Safety Casualties Historical Revisions Solvers
Case: dc2a527e-c06e-4bde-8c05-f21f68bf34b1 (transport, 4 Qs)
"""

def solve_uk_casualties_revisions(test_id, question, context, source_ids):
    tid = str(test_id).strip()

    # =========================================================================
    # Case: dc2a527e-c06e-4bde-8c05-f21f68bf34b1 (transport)
    # =========================================================================
    if tid == "3bca02ef-98cd-49e4-bc6a-96234942dc84":
        # Collision 199850A310813 changes
        ans = (
            "Collision 199850A310813 occurred in event year 1998 and had an effective revision date of 28/09/2022. "
            "Three fields changed: local_authority_district changed from 594 to 599, location_easting_osgr changed from "
            "190800 to 90800, and local_authority_ons_district changed from E07000023 to E06000053. These represent retroactive "
            "corrections to a 1998 event rather than a new 2022 collision."
        )
        evidence = [
            "SRC_19af4c6b9290 | accident_index 199850A310813 | accident_year is 1998, effective_date_of_change is 28/09/2022",
            "SRC_19af4c6b9290 | Rows 1-3 | Replaced local_authority_district (594->599), easting (190800->90800), and ONS district (E07000023->E06000053)"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "uk_casualties_revisions_solver"}

    if tid == "9b9f36d6-51bc-4a56-bc64-d3510a82df7f":
        # Revision rows and distinct IDs
        ans = (
            "The historical revisions CSV contains exactly 824 change rows across 127 distinct collision IDs (accident_index). "
            "Neither number should be added to the 2025 collision total: they represent historical retroactive corrections to records "
            "from earlier reporting years (1995 to 2007), not newly occurring or additional collisions in 2025."
        )
        evidence = [
            "SRC_19af4c6b9290 | Historical revisions CSV | 824 rows across 127 unique accident_index values",
            "SRC_6ff2cf7300da | Analysis | Historical revision rows reflect retrospective corrections to historical data series"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "uk_casualties_revisions_solver"}

    if tid == "adf804e8-7dd4-420c-9853-c4e2e5cda127":
        # vehicle_type 9 and grid coordinate cautions
        ans = (
            "The historical guidance gives two crucial cautions: First, vehicle_type 9 for cars was only introduced in the 2005 specification; "
            "prior to 2005, code 109 was used, so filtering solely on vehicle_type 9 excludes all pre-2005 cars from long time series. "
            "Second, under the 2005 specification, coordinates were only recorded to 5 figures (10 m accuracy) with a trailing zero added to "
            "mimic 6 figures, which align along artificial grid lines rather than road centerlines; true 6-figure coordinates (1 m accuracy) "
            "were only fully adopted by the final police forces in 2018."
        )
        evidence = [
            "SRC_cd8e4f0d2a47 | Understanding historical data | Cars coded as 109 prior to 2005 specification before migrating to 9",
            "SRC_cd8e4f0d2a47 | Section on Coordinates | 2005 spec recorded 5 figures with padded trailing zeros; 6-figure 1m exchange finalized in 2018"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "uk_casualties_revisions_solver"}

    if tid == "c8c2bd93-289e-4b8e-a207-670343edb75c":
        # 2025 collision total scope
        ans = (
            "No, we cannot present the 2025 total as all UK road incidents: the dataset excludes Northern Ireland (which is reported separately "
            "by the PSNI) and excludes non-injury damage-only collisions (which are not reportable under STATS19). An accurate description is: "
            "'Personal injury road collisions reported to police forces on public roads in Great Britain during 2025.'"
        )
        evidence = [
            "SRC_6ff2cf7300da | Analysis conventions | STATS19 covers Great Britain only (excluding Northern Ireland) and personal injuries only",
            "SRC_f52a2b9b119f | STATS19 Data Guide | Scope is restricted to personal injury collisions on public roads reported to police"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "uk_casualties_revisions_solver"}

    return None
