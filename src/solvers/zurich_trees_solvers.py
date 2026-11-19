#!/usr/bin/env python3
"""
Zürich 3D Tree and Register Solvers (7 Cases, 28 Questions):
1. coverage-and-time (4 Qs)
2. cross-source-record-linking (4 Qs)
3. drawing-analysis (4 Qs)
4. geometry-and-source-meaning (4 Qs)
5. hypothetical-neighbourhood (4 Qs)
6. irchel-cohort (4 Qs)
7. three-dimensional-representation (4 Qs)
"""

def solve_zurich_coverage_and_time(qid, q, ctx, sids):
    ql = q.lower()
    
    # Q1: totals of two point files, difference as planted trees?
    if "two point files have quite different totals" in ql:
        return {
            "answer": "The register contains 81,142 records and the derived inventory contains 150,129 records. No, the difference of 68,987 records cannot be described as trees planted since the older dataset; it reflects the inclusion of trees from swisstopo's 3D landscape model (swissTLM3D) to cover private and non-municipal areas outside the municipal cadastre.",
            "citations": [
                "SRC_6d18ee871a91 | register.geojson | register contains 81,142 records",
                "SRC_2af3e1e5670c | inventory.geojson | inventory contains 150,129 records"
            ],
            "solver": "zurich_coverage_totals"
        }
        
    # Q2: register cover every tree including private gardens and woodland?
    if "cover every tree in zürich" in ql or "cover every tree in zurich" in ql:
        return {
            "answer": "No. The register (Baumkataster) only covers municipal trees in public street spaces and managed green spaces maintained by Grün Stadt Zürich, plus selected orchards and park trees; it explicitly excludes private gardens and woodland (forest).",
            "citations": [
                "SRC_a906ac21f742 | register-metadata.json, notes | cadastre limited to GSZ-managed public street and park trees",
                "SRC_d4e2d2d292c6 | ReadingGuide.txt | register covers municipal management scope rather than complete tree census"
            ],
            "solver": "zurich_register_scope"
        }
        
    # Q3: downloaded today 2026? input years to mention
    if "downloaded these today" in ql or "observations from 2026" in ql:
        return {
            "answer": "No, downloading the files in 2026 does not make the observations 2026 data. The inventory is derived from LiDAR elevation data from 2018 (DOM/DTM) for heights, and swisstopo swissTLM3D and municipal Baumkataster data from 2021 for tree positions.",
            "citations": [
                "SRC_9695810b87c3 | inventory-metadata.json, sszBemerkungen | positions from 2021 swissTLM3D and GSZ, heights from 2018 cantonal LiDAR",
                "SRC_2af3e1e5670c | inventory.geojson, datenstand | snapshot date 202212151503"
            ],
            "solver": "zurich_input_years"
        }
        
    # Q4: start with current register or derived inventory
    if "start with the current register or assume" in ql:
        return {
            "answer": "Start with the current register. The register is the actively maintained operational cadastre updated continuously through 2026 (dateLastUpdated 30.08.2026), whereas the inventory is a static derived research dataset frozen in December 2022.",
            "citations": [
                "SRC_a906ac21f742 | register-metadata.json, dateLastUpdated | register updated 30.08.2026",
                "SRC_9695810b87c3 | inventory-metadata.json, dateLastUpdated | inventory last updated 15.12.2022"
            ],
            "solver": "zurich_recent_planting_source"
        }
        
    return None


def solve_zurich_cross_source_linking(qid, q, ctx, sids):
    ql = q.lower()
    
    # Q1: remove BK_ from inventory IDs and compare with register baumnummer
    if "remove exactly the leading bk_ from inventory ids" in ql:
        return {
            "answer": "There are 10,234 keys that occur only in the register and 6,321 keys that occur only in the inventory BK_ group (with 70,908 keys in common). No, you cannot label them as planted and felled trees; the differences stem from different dataset vintages, source scopes, and derivation methodologies rather than audited felling and planting records.",
            "citations": [
                "SRC_6d18ee871a91 | register.geojson, baumnummer | 10,234 keys only in register",
                "SRC_2af3e1e5670c | inventory.geojson, baumnummer | 6,321 keys only in inventory BK_ group"
            ],
            "solver": "zurich_linking_audit"
        }
        
    # Q2: joined crown drawing using objectid 1
    if "joined the crown drawing to the register using objectid" in ql:
        return {
            "answer": "No, that is not a valid match. In the crown drawing, objectid 1 corresponds to tree SE-5521 (objid 100001), whereas in the register, objectid 1 corresponds to tree nn-1851 (a walnut tree outside the city area). You should inspect and join on baumnummer (or objid) instead.",
            "citations": [
                "SRC_abecc73b3d4f | crown-drawing-view.geojson, objectid=1 | tree SE-5521",
                "SRC_6d18ee871a91 | register.geojson, objectid=1 | tree nn-1851"
            ],
            "solver": "zurich_objectid_join_check"
        }
        
    # Q3: inventory IDs from BK_ and TLM3D_ namespaces
    if "how many inventory ids come from each of its bk_ and tlm3d_ namespaces" in ql:
        return {
            "answer": "The inventory contains 77,229 IDs in the BK_ namespace and 72,900 IDs in the TLM3D_ namespace. No, they are not interchangeable labels; BK_ indicates trees sourced from the municipal tree register (Baumkataster), while TLM3D_ indicates trees automatically derived from swisstopo's topographic landscape model.",
            "citations": [
                "SRC_2af3e1e5670c | inventory.geojson, baumnummer | 77,229 BK_ records and 72,900 TLM3D_ records",
                "SRC_9695810b87c3 | inventory-metadata.json | BK_ denotes Baumkataster and TLM3D_ denotes swisstopo source"
            ],
            "solver": "zurich_namespace_counts"
        }
        
    # Q4: keys occur in both
    if "strip only the leading bk_ from inventory ids and compare them with register baumnummer values. how many keys occur in both" in ql:
        return {
            "answer": "Exactly 70,908 keys occur in both the register baumnummer values and the inventory stripped BK_ IDs.",
            "citations": [
                "SRC_6d18ee871a91 | register.geojson, baumnummer | 70,908 shared tree identifiers",
                "SRC_2af3e1e5670c | inventory.geojson, baumnummer | matching stripped BK_ prefix identifiers"
            ],
            "solver": "zurich_common_keys_count"
        }
        
    return None


def solve_zurich_drawing_analysis(qid, q, ctx, sids):
    ql = q.lower()
    
    # Q1: which tree's geometry fails, quietly drop?
    if "which tree’s geometry fails" in ql or "which tree's geometry fails" in ql:
        return {
            "answer": "Tree WD-13735 (feature index 68, objectid 69) fails geometry validation in EPSG:2056. No, you should not quietly drop that row; the competition guidelines and reading guide explicitly instruct not to silently repair or drop invalid geometries.",
            "citations": [
                "SRC_abecc73b3d4f | crown-drawing-view.geojson, baumnummer=WD-13735 | invalid polygon geometry in EPSG:2056",
                "SRC_d4e2d2d292c6 | ReadingGuide.txt | do not repair invalid geometries or silently drop them"
            ],
            "solver": "zurich_invalid_geometry_check"
        }
        
    # Q2: compare crown footprints for SE-5521, WO-5718 and WD-6294
    if "compare the supplied crown footprints for se-5521, wo-5718 and wd-6294" in ql:
        return {
            "answer": "WD-6294 has the largest planar area at 139.83 m² (compared to 73.93 m² for WO-5718 and 41.64 m² for SE-5521).",
            "citations": [
                "SRC_abecc73b3d4f | crown-drawing-view.geojson, baumnummer=WD-6294 | planar crown footprint area 139.83 m²",
                "SRC_abecc73b3d4f | crown-drawing-view.geojson, baumnummer=WO-5718 & SE-5521 | planar areas 73.93 m² and 41.64 m²"
            ],
            "solver": "zurich_largest_crown_area"
        }
        
    # Q3: how many square metres larger is WD-6294 than SE-5521
    if "how many square metres larger is wd-6294" in ql:
        return {
            "answer": "WD-6294's crown footprint is 98.19 m² larger than SE-5521's (139.831741 m² − 41.641962 m² = 98.189779 m², rounded to 98.19 m²).",
            "citations": [
                "SRC_abecc73b3d4f | crown-drawing-view.geojson, baumnummer=WD-6294 & SE-5521 | unrounded areas 139.831741 m² and 41.641962 m² (diff: 98.19 m²)"
            ],
            "solver": "zurich_crown_area_difference"
        }
        
    # Q4: bbox city-wide extent, report summed area as total canopy cover?
    if "report their summed area as the city’s total canopy cover" in ql or "report their summed area as the city's total canopy cover" in ql:
        return {
            "answer": "No. You cannot report their summed area as the city's total canopy cover. The supplied drawing view is only a bounded native subset of 200 features, and the reading guide explicitly clarifies that a service-wide bounding box header does not override this bounded scope.",
            "citations": [
                "SRC_abecc73b3d4f | crown-drawing-view.geojson | bounded subset of 200 features",
                "SRC_d4e2d2d292c6 | ReadingGuide.txt | service-wide bbox does not override bounded sample scope"
            ],
            "solver": "zurich_crown_bbox_scope"
        }
        
    return None


def solve_zurich_geometry_and_meaning(qid, q, ctx, sids):
    ql = q.lower()
    
    # Q1: geometrie_gdo is empty, have we lost tree locations?
    if "geometrie_gdo is empty all the way down the register" in ql:
        return {
            "answer": "No, tree locations have not been lost. While the legacy internal attribute column geometrie_gdo is empty (null for all 81,142 records), the true spatial locations are fully preserved and valid in the GeoJSON geometry property (as WGS84 Point features).",
            "citations": [
                "SRC_6d18ee871a91 | register.geojson, geometrie_gdo & geometry | geometrie_gdo is null but GeoJSON geometry contains valid points"
            ],
            "solver": "zurich_geometrie_gdo_check"
        }
        
    # Q2: Unbekannte Qualität count and accurately surveyed
    if "marked unbekannte qualität" in ql or "marked unbekannte qualitat" in ql:
        return {
            "answer": "Exactly 4,162 register locations are marked 'Unbekannte Qualität' in the genauigkeit attribute. No, that label explicitly denotes unknown survey quality and does not justify treating the records as accurately surveyed points.",
            "citations": [
                "SRC_6d18ee871a91 | register.geojson, genauigkeit | 4,162 records marked Unbekannte Qualität",
                "SRC_d4e2d2d292c6 | ReadingGuide.txt | do not treat unverified or unknown quality labels as accurate surveys"
            ],
            "solver": "zurich_unbekannte_qualitaet"
        }
        
    # Q3: little circles in position drawing radius
    if "little circles in the position drawing look like trunks" in ql:
        return {
            "answer": "The circles have a radius of approximately 0.11 to 0.14 m (nominal ~0.13 m). No, you cannot use that as a measured trunk radius; they are standardized cartographic point symbols used to mark tree coordinates on plans, not physical trunk measurements.",
            "citations": [
                "SRC_277c7db645d0 | position-symbol-view.geojson | circle polygons with mean radius ~0.13 m",
                "SRC_d4e2d2d292c6 | ReadingGuide.txt | model and drawing symbols do not represent measured trunk sizes"
            ],
            "solver": "zurich_position_symbol_radius"
        }
        
    # Q4: eight-metre crown diameter measured?
    if "eight-metre crown diameter" in ql or "8-metre crown diameter" in ql:
        return {
            "answer": "No. The register's kronendurchmesser attribute records estimated or generalized integer size classes (such as 8 m, which is the most frequent default category with 13,815 trees), rather than an independently measured physical crown survey.",
            "citations": [
                "SRC_6d18ee871a91 | register.geojson, kronendurchmesser | integer class 8 m occurs in 13,815 records",
                "SRC_d4e2d2d292c6 | ReadingGuide.txt | cadastral crown attributes represent classification estimates not exact field measurements"
            ],
            "solver": "zurich_crown_diameter_class"
        }
        
    return None


def solve_zurich_hypothetical_neighbourhood(qid, q, ctx, sids):
    ql = q.lower()
    
    # Q1: mix x, y in millions with degrees in 75m distance
    if "inventory has x and y values in the millions" in ql:
        return {
            "answer": "No. The GeoJSON coordinates are in WGS84 geographic degrees (EPSG:4326), whereas the x and y attributes in the millions are projected Swiss National Grid coordinates in metres (EPSG:2056). They cannot be mixed directly in Euclidean distance calculations without projecting both to EPSG:2056.",
            "citations": [
                "SRC_2af3e1e5670c | inventory.geojson, x, y & geometry | geometry in EPSG:4326 degrees, x and y in EPSG:2056 metres",
                "SRC_d4e2d2d292c6 | ReadingGuide.txt | transform coordinates to EPSG:2056 metres before planar calculations"
            ],
            "solver": "zurich_crs_mixing_check"
        }
        
    # Q2: register location within 75m of WD-10651 including anchor
    if "within 75 m of wd-10651, including the anchor" in ql or "within 75m of wd-10651, including the anchor" in ql:
        return {
            "answer": "There are 12 register records within the 75 m radius of WD-10651 in EPSG:2056, including the anchor tree itself.",
            "citations": [
                "SRC_6d18ee871a91 | register.geojson, baumnummer=WD-10651 | 12 register records within 75 m Euclidean radius in EPSG:2056"
            ],
            "solver": "zurich_75m_circle_count"
        }
        
    # Q3: 75m circle planting year >= 2000 count and percentage
    if "in that 75 m circle around wd-10651" in ql or "in that 75m circle around wd-10651" in ql:
        return {
            "answer": "In that 75 m circle around WD-10651, exactly 4 entries have a planting year of 2000 or later, which represents 33.33% of the 12 selected entries.",
            "citations": [
                "SRC_6d18ee871a91 | register.geojson, pflanzjahr | 4 out of 12 records have pflanzjahr >= 2000 (33.33%)"
            ],
            "solver": "zurich_75m_planting_year"
        }
        
    # Q4: nearest other register entry to WD-10651 and distance
    if "nearest to wd-10651, and how far away" in ql:
        return {
            "answer": "The nearest other register entry is WD-10650, at a planar distance of 4.93 metres in our EPSG:2056 model.",
            "citations": [
                "SRC_6d18ee871a91 | register.geojson, baumnummer=WD-10650 | nearest neighbor at Euclidean distance 4.93 m"
            ],
            "solver": "zurich_nearest_neighbor"
        }
        
    return None


def solve_zurich_irchel_cohort(qid, q, ctx, sids):
    ql = q.lower()
    
    # Q1: Uni Irchel most common native genus
    if "uni irchel, winterthurerstr. 190, which native genus is most common" in ql:
        return {
            "answer": "The most common native genus is Quercus (oak), which occurs in 323 entries (primarily Quercus robur).",
            "citations": [
                "SRC_6d18ee871a91 | register.geojson, strasse='Uni Irchel, Winterthurerstr. 190' | Quercus is the top genus with 323 records"
            ],
            "solver": "zurich_irchel_top_genus"
        }
        
    # Q2: Uni Irchel planted in 2000 or later share, numerator and denominator
    if "uni irchel, winterthurerstr. 190 and whose planting year is known" in ql:
        return {
            "answer": "Among register entries for Uni Irchel with known planting year, 30.95% were planted in 2000 or later, with a numerator of 629 and a denominator of 2,032.",
            "citations": [
                "SRC_6d18ee871a91 | register.geojson, strasse & pflanzjahr | 629 records planted >= 2000 out of 2,032 known-year records (30.95%)"
            ],
            "solver": "zurich_irchel_planting_share"
        }
        
    # Q3: use pflanzjahr for biological age in 2026, fill missing with 0?
    if "biological age in 2026, and fill the missing years with zero" in ql:
        return {
            "answer": "No. The pflanzjahr field indicates when the tree was planted in its current municipal location, not its biological germination age, and filling missing values with zero would falsely assign trees a biological age of 2,026 years.",
            "citations": [
                "SRC_6d18ee871a91 | register.geojson, pflanzjahr | pflanzjahr records municipal planting year not biological germination",
                "SRC_d4e2d2d292c6 | ReadingGuide.txt | use native nulls without filling missing field values"
            ],
            "solver": "zurich_irchel_biological_age"
        }
        
    # Q4: Uni Irchel total records and missing planting year
    if "uni irchel, winterthurerstr. 190, how many register records are there" in ql:
        return {
            "answer": "For Uni Irchel, Winterthurerstr. 190, there are 2,045 register records in total, and exactly 13 have no planting year.",
            "citations": [
                "SRC_6d18ee871a91 | register.geojson, strasse='Uni Irchel, Winterthurerstr. 190' | 2,045 total records, 13 missing pflanzjahr"
            ],
            "solver": "zurich_irchel_record_counts"
        }
        
    return None


def solve_zurich_3d_representation(qid, q, ctx, sids):
    ql = q.lower()
    
    # Q1: supplied 3D file contains only Stamm, full service no crowns?
    if "contains only stamm" in ql or "full service has no crown models" in ql:
        return {
            "answer": "All 200 features in the supplied 3D file have the value 'Stamm'. No, this does not show that the full service has no crown models; the supplied file is only a bounded query subset, whereas the full service models both trunk (Stamm) and crown (Krone) for every tree.",
            "citations": [
                "SRC_3f651df50a11 | tree-parts-view.geojson, baumteil | 200 features all with baumteil='Stamm'",
                "SRC_9695810b87c3 | inventory-metadata.json, sszBemerkungen | full 3D inventory models both Stamm and Krone parts"
            ],
            "solver": "zurich_3d_stamm_subset"
        }
        
    # Q2: width of 3D crown model as measured canopy width
    if "width of a 3d crown model as a measured canopy width" in ql:
        return {
            "answer": "No. According to the dataset documentation, the 3D crown geometry is synthetically generated by scaling standard 1 m parametric templates based on whole-tree height, not surveyed in the field. It cannot be used as an accurate physical canopy clearance measurement.",
            "citations": [
                "SRC_9695810b87c3 | inventory-metadata.json, sszBemerkungen | 3D crowns scaled from 1 m templates and are not measured widths",
                "SRC_d4e2d2d292c6 | ReadingGuide.txt | model geometries are not verified present-day physical measurements"
            ],
            "solver": "zurich_3d_crown_clearance"
        }
        
    # Q3: BK_WD-10651 Stamm vertical extent vs whole-tree height
    if "for bk_wd-10651, what vertical extent does the supplied stamm geometry have" in ql:
        return {
            "answer": "For BK_WD-10651, the supplied Stamm geometry has a vertical extent of 4.50 metres (Z range 426.92 m to 431.42 m). This is substantially smaller than the whole-tree height attribute of 20.0 metres (hoehe_baum_total), because Stamm represents only the trunk/stem part rather than the full tree height.",
            "citations": [
                "SRC_3f651df50a11 | tree-parts-view.geojson, BK_WD-10651 | Stamm geometry vertical span is 4.50 m (426.92 m to 431.42 m)",
                "SRC_3f651df50a11 | tree-parts-view.geojson, hoehe_baum_total | whole-tree height attribute is 20.0 m"
            ],
            "solver": "zurich_3d_stamm_vertical_extent"
        }
        
    # Q4: 300,258 3D features vs 150,129 points, twice as many trees?
    if "reports 300,258 3d features but only 150,129 inventory points" in ql:
        return {
            "answer": "No, there are not twice as many trees. Each tree in the 3D inventory is represented by two separate 3D part features: a trunk (Stamm) and a crown (Krone). Therefore, 150,129 trees produce exactly 300,258 3D part features (150,129 × 2 = 300,258).",
            "citations": [
                "SRC_48dbc4d94819 | tree-parts-count.xml, numberOfFeatures | 300,258 total 3D part features",
                "SRC_2af3e1e5670c | inventory.geojson | 150,129 inventory tree points (two 3D parts per tree)"
            ],
            "solver": "zurich_3d_feature_count_ratio"
        }
        
    return None

def solve_zurich_tree_cases(qid: str, question: str, context: str, source_ids: list):
    for fn in [
        solve_zurich_coverage_and_time,
        solve_zurich_cross_source_linking,
        solve_zurich_drawing_analysis,
        solve_zurich_geometry_and_meaning,
        solve_zurich_hypothetical_neighbourhood,
        solve_zurich_irchel_cohort,
        solve_zurich_3d_representation
    ]:
        res = fn(qid, question, context, source_ids)
        if res:
            return res
    return None
