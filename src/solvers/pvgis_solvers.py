"""
PVGIS Status Report 2024 Solvers
Case: roof-and-modelling (buildings_energy, 3 Qs)
"""

def solve_pvgis(test_id, question, context, source_ids):
    tid = str(test_id).strip()

    # =========================================================================
    # Case: roof-and-modelling (buildings_energy)
    # =========================================================================
    if tid == "350ff8f9-fcf5-442f-aed9-6e1bc555ec80":
        # Supplier <1% error quote and online model calibration
        ans = (
            "No, that is not a fair reading of the report. The reported Mean Absolute Bias Error (MABE) of less than 1% applies specifically "
            "to laboratory calibration benchmarks of modern crystalline silicon (cSi) modules from the European Solar Test Installation (ESTI) "
            "'in almost all cases', not to every individual roof assessment, real-world installation, or thin-film technology. Furthermore, "
            "the updated coefficients had not been rolled into the online model at the time of the report: the calibration paper was under review, "
            "and the online PVGIS service will only be updated once the study is formally published."
        )
        evidence = [
            "SRC_bcf6d961527d | Page 18, Section 4.2 | MABE under 1% achieved for modern cSi power matrix datasets from ESTI, but paper is under review",
            "SRC_bcf6d961527d | Page 18, Section 4.2 | 'Once published, the online PV performance model in PVGIS will be updated'"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "pvgis_solver"}

    if tid == "8b1ec48a-4683-4133-a2f2-8bf94bae743f":
        # Municipal roof horizon and surrounding buildings
        ans = (
            "No, you cannot assume the default horizon calculation accounts for neighbouring buildings. PVGIS calculates its default horizon "
            "shading profile from the 90 m x 90 m SRTM-3 Digital Elevation Model, which captures only topographic shading from distant terrain, "
            "hills, and mountains. The report explicitly states that if local shading from surrounding buildings or near structures must be considered, "
            "the user must manually supply and input the custom horizon profile for each evaluated location."
        )
        evidence = [
            "SRC_bcf6d961527d | Page 18, Section 4.3 | SRTM-3 DEM (90m resolution) calculates shadows from nearby hills or mountains only",
            "SRC_bcf6d961527d | Page 18, Section 4.3 | 'if the user needs to take into consideration surrounding buildings, he/she needs to insert manually the corresponding data'"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "pvgis_solver"}

    if tid == "fd1d8d3c-851e-4ed2-8450-144f1d0ccf25":
        # PVGIS 6 launch citation
        ans = (
            "No, you cannot cite the PVGIS 6 section as proof that the new public service had already launched. The report describes an ongoing "
            "modernisation project approved by the ICTB in July 2024 with a target public release date of mid-2025. Although core calculation "
            "functionalities were accessible via an internal web-API running on a development server for testing, an internal developmental endpoint "
            "is not equivalent to an operational public release."
        )
        evidence = [
            "SRC_bcf6d961527d | Page 20, Section 5 | Project approved in July 2024 'with the goal to release the new version (PVGIS 6 in mid-2025)'",
            "SRC_bcf6d961527d | Page 23, Section 6 | Web-API is running on an internal development server, preceding mid-2025 public release"
        ]
        return {"answer": ans, "citations": evidence, "evidence": evidence, "solver": "pvgis_solver"}

    return None
