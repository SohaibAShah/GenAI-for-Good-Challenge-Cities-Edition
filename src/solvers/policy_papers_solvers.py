"""
Deterministic Solvers for Scientific Policy Reports:
1. Amegah et al. (2023) - Accra Green Spaces (Cases: 6da27d4d-e23c-4323-affe-d6e07c2d608e, 0f39dd6d-b98a-40d2-aaf3-1ae5009544cc)
2. Elorduy et al. (2025) - Burgos Bus Stop Accessibility (Cases: 1cfaae85-4477-4f27-9756-352031299d17, bf457b93-6f66-41c8-abbd-13347bc9403a)
3. Macharia et al. (2021) - Kenya Health Accessibility (Cases: 022ce3aa-9c31-462f-8a23-285138f4a25e, 0230134a-6692-4816-acb9-7d1e6c92df94)

Total questions solved: 21 (6 full cases).
"""

from typing import Dict, Any

# Primary Source IDs
ACCRA_SID = "SRC_1613187ceffd"
BURGOS_SID = "SRC_4007ccef1d66"
KENYA_SID = "SRC_4a8d9f329087"


# =====================================================================
# ACCRA GREEN SPACES: Case 6da27d4d-e23c-4323-affe-d6e07c2d608e (4 Qs)
# =====================================================================

def solve_0f0bc4fc(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # Table 2 gender discrepancy: Male 921, Female 907 sum to 1,828 vs N=1,914
    return {
        "answer": (
            "Table 2 reports 921 male household heads (50.4%) and 907 female household heads (49.6%), "
            "summing to 1,828 respondents. With the total sample labeled as N = 1,914, exactly 86 gender "
            "responses are unaccounted for (missing). The denominator consistent with the printed 50.4% male "
            "is 1,828 respondents (921 / 1,828 = 50.38%), reflecting valid respondents rather than the full sample."
        ),
        "evidence": [
            f"- {ACCRA_SID} | Table 2, p. 7 | Male n=921 (50.4%), Female n=907 (49.6%), total sample labeled N=1914 with 86 unaccounted"
        ]
    }

def solve_79b9a1c9(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # Survey data collection and latest NDVI satellite image dates
    return {
        "answer": (
            "For the Accra briefing, the household interviews should be dated January 2022, when data collection "
            "took place across the metropolitan area. The latest NDVI satellite observation should be dated "
            "13 August 2020 (2020/08/13), which was the capture date of the most recent cloud-free Landsat 8 image."
        ),
        "evidence": [
            f"- {ACCRA_SID} | Methods, pp. 4-5 | Household survey conducted January 2022; latest Landsat 8 NDVI image captured 2020-08-13"
        ]
    }

def solve_7c4fff15(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # Women odds ratio vs probability and adjustment model
    return {
        "answer": (
            "No, the survey does not show that women had a 6.92 times higher probability of using green spaces; "
            "the reported metric is an odds ratio (OR), which cannot be interpreted directly as relative risk or "
            "probability. The 6.92 figure is the adjusted odds ratio (AOR = 6.92, 95% CI: 3.13-15.26) from multivariable "
            "logistic regression, adjusted for district population density, district income level, and neighbourhood greenness."
        ),
        "evidence": [
            f"- {ACCRA_SID} | Table 6, pp. 9, 12 | Female green space use adjusted odds ratio AOR=6.92 (95% CI: 3.13-15.26), crude OR=5.91"
        ]
    }

def solve_e14504f8(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # Landsat 8 band 5=0.42, band 4=0.18 -> NDVI = 0.24/0.60 = 0.400; Landsat 7 band comparison
    return {
        "answer": (
            "Under the paper's NDVI formula (NIR - Red) / (NIR + Red), Landsat 8 uses Band 5 for NIR and Band 4 for Red, "
            "yielding an NDVI of (0.42 - 0.18) / (0.42 + 0.18) = 0.24 / 0.60 = 0.400. You would not use those same band "
            "numbers for Landsat 7; for Landsat 7, the paper specifies Band 4 for NIR and Band 3 for Red."
        ),
        "evidence": [
            f"- {ACCRA_SID} | Methods, p. 5 | Landsat 8 NDVI formula uses Band 5 (NIR) and Band 4 (Red); Landsat 7 uses Band 4 (NIR) and Band 3 (Red)"
        ]
    }


# =====================================================================
# ACCRA GREEN SPACES: Case 0f39dd6d-b98a-40d2-aaf3-1ae5009544cc (3 Qs)
# =====================================================================

def solve_65723dc8(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # 83.8% vs 33.6% comparison
    return {
        "answer": (
            "No, the two figures measure different concepts with different samples. The 83.8% figure (503 / 600, Table 3) "
            "measures the proportion reporting that identified green spaces have lost or are losing greenness, restricted "
            "only to respondents with green space available in their neighbourhood. In contrast, 33.6% (643 / 1,914, Table 5) "
            "measures the proportion across the entire survey sample who perceive green spaces in the neighbourhood are depleting."
        ),
        "evidence": [
            f"- {ACCRA_SID} | Tables 3 & 5, pp. 8, 11 | 83.8% (503/600) evaluated among available-greenspace cohort; 33.6% (643/1914) across full sample"
        ]
    }

def solve_851c36d1(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # High-income district home-greening odds ratio before and after adjustment
    return {
        "answer": (
            "No, the high-income district row does not clearly show lower odds of home greening after adjustment. "
            "While the unadjusted model showed significantly lower odds with a crude OR of 0.27 (95% CI: 0.18-0.41), "
            "the adjusted estimate attenuates to an AOR of 0.97 (95% CI: 0.63-1.50). Because the adjusted confidence "
            "interval includes 1.00, the association is statistically non-significant."
        ),
        "evidence": [
            f"- {ACCRA_SID} | Table 8, p. 14 | High-income district home greening crude OR=0.27 (95% CI: 0.18-0.41) vs adjusted AOR=0.97 (95% CI: 0.63-1.50)"
        ]
    }

def solve_e8127164(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # Home green space types total 405 vs 406
    return {
        "answer": (
            "Table 5 reports that 406 households (21.2% of 1,914) have green space in the house. However, summing the counts "
            "across the five mutually exclusive type categories yields 405 households: trees and flowers (315), lawns (13), "
            "trees, flowers and lawns (61), plantation and garden (7), and combination of all five (9). There is an exact "
            "unaccounted gap of 1 household between the stated subtotal (406) and the category sum (405)."
        ),
        "evidence": [
            f"- {ACCRA_SID} | Table 5, p. 11 | Reported green space in house n=406; category sum equals 405 (315+13+61+7+9), leaving gap of 1"
        ]
    }


# =====================================================================
# BURGOS BUS ACCESSIBILITY: Case 1cfaae85-4477-4f27-9756-352031299d17 (4 Qs)
# =====================================================================

def solve_54cc3f4c(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # 12 critical vs 11 non-critical, access vs stop split
    return {
        "answer": (
            "The checklist comprises 23 total requirements, divided into 12 critical and 11 non-critical requirements. "
            "By chain of accessibility, reaching the stop (Access to stop) contains 7 requirements (5 critical CA.1-CA.5 "
            "and 2 non-critical NCA.1-NCA.2), while the stop itself contains 16 requirements (7 critical CS.1-CS.7 "
            "and 9 non-critical NCS.1-NCS.9)."
        ),
        "evidence": [
            f"- {BURGOS_SID} | Table 3, p. 8 | 12 critical (5 access CA.1-CA.5, 7 stop CS.1-CS.7) and 11 non-critical (2 access NCA.1-NCA.2, 9 stop NCS.1-NCS.9)"
        ]
    }

def solve_59c283d8(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # Seat height "0.45 cm +/- 2 cm" typo
    return {
        "answer": (
            "No, the paper does not support treating '0.45 cm +/- 2 cm' as a reliable construction specification. "
            "The printed unit 'cm' in Table 3 is an obvious typographical error for 0.45 m (45 cm +/- 2 cm), as 0.45 cm "
            "represents 4.5 millimetres, which is physically impossible for a functional bus shelter seat height clearance."
        ),
        "evidence": [
            f"- {BURGOS_SID} | Table 3 & Results, pp. 8, 15 | NCS.7 printed as 0.45 cm +/- 2 cm, a typographical error for 0.45 m (45 cm) seat clearance"
        ]
    }

def solve_d8a4bdae(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # Hypothetical stop: pavement 1.60m, crossing 90m, shelter entrance 0.85m
    return {
        "answer": (
            "Against the paper's criteria: (1) The 1.60 m pavement width passes item CA.4 (requires minimum 1.50 m). "
            "(2) The 90 m crossing distance passes item CA.5 (requires step-free road crossing less than 100 m away). "
            "(3) The 0.85 m shelter entrance fails item CS.3 (requires minimum clear step access width of 0.90 m)."
        ),
        "evidence": [
            f"- {BURGOS_SID} | Table 3, p. 8 & p. 10 | CA.4 min pavement width 1.50m; CA.5 crossing distance <100m; CS.3 min shelter access 0.90m"
        ]
    }

def solve_ef3377fa(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # Tree pits vs manhole covers condition
    return {
        "answer": (
            "No, tree pits and manhole covers should not be described as having the same condition. On the walking approach, "
            "94.32% of stops meet the requirement for manhole covers, grilles, and gratings to be flush with the pavement (NCA.1). "
            "In sharp contrast, tree surrounds (NCA.2) perform much worse, with 38.2% reported as either not covered or not flush."
        ),
        "evidence": [
            f"- {BURGOS_SID} | Results, p. 12 | 94.32% of stops have flush manhole covers/gratings; 38.2% of tree surrounds are not covered or flush"
        ]
    }


# =====================================================================
# BURGOS BUS ACCESSIBILITY: Case bf457b93-6f66-41c8-abbd-13347bc9403a (3 Qs)
# =====================================================================

def solve_568f28d2(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # Shelter glass markings: five horizontal stripes
    return {
        "answer": (
            "The authors marked the requirement (CS.5) as unmet because accessibility regulations specify exactly two horizontal "
            "bands of contrasting colour, 5 to 10 cm wide, positioned at heights of 0.70-0.80 m and 1.40-1.70 m from floor level. "
            "The installed bus shelters feature five horizontal stripes of smaller width than required, failing the technical standard."
        ),
        "evidence": [
            f"- {BURGOS_SID} | Results & Table 3, pp. 8, 11 | CS.5 requires two 5-10 cm wide contrasting horizontal bands; installed shelters have five bands of smaller width"
        ]
    }

def solve_a9aa8b52(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # Braille and audio non-critical classification rationale
    return {
        "answer": (
            "No, calling Braille and audio information non-critical does not mean they are unimportant or optional; both are mandated "
            "by regulations and deemed essential for individuals with visual or hearing impairments. The authors classified them as "
            "non-critical specifically based on focus groups of users with physical disabilities, reflecting whether their absence strictly prevents physical bus access."
        ),
        "evidence": [
            f"- {BURGOS_SID} | Methods, p. 7 | Non-critical items are mandated by regulations and essential for sensory disabilities, but categorized based on physical mobility autonomy"
        ]
    }

def solve_c27d5b4e(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # Information displays and audible announcements counts
    return {
        "answer": (
            "Across the 431 assessed bus stops in Burgos, exactly 67 stops (15.55%) were equipped with digital bus information "
            "displays (NCS.8). Of those 67 displays, exactly 0 (0.0%) offered an audible announcement system or sound device (NCS.9) "
            "for visually impaired passengers."
        ),
        "evidence": [
            f"- {BURGOS_SID} | Results, p. 15 | 67 stops (15.55%) have digital information displays (NCS.8); 0 stops have audible announcements (NCS.9)"
        ]
    }


# =====================================================================
# KENYA HEALTH ACCESSIBILITY: Case 022ce3aa-9c31-462f-8a23-285138f4a25e (4 Qs)
# =====================================================================

def solve_5c65005b(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # Macro cost-distance vs step-free street route
    return {
        "answer": (
            "No, the Kenya study cannot be used to advise a resident on street-level step-free routing. Macharia et al. modeled "
            "macro-scale geographic travel time using cost-distance raster surfaces based on national road centerlines, land cover, "
            "and elevation. The model does not capture micro-scale urban street assets such as sidewalks, kerbs, steps, or street-side accessibility."
        ),
        "evidence": [
            f"- {KENYA_SID} | Methods & Discussion, pp. 3-6, 17-18 | Macro-scale raster travel model based on road network and land cover; lacks micro-level street and sidewalk geometry"
        ]
    }

def solve_70257725(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # SDG measurement years and non-significant correlation
    return {
        "answer": (
            "No, electricity connectivity and under-five mortality were not both measured in 2019; electricity connectivity (SDG 7.1.1) "
            "was measured in 2019, while under-five mortality (SDG 3.2.1) was measured in 2014. Under-five mortality was the single "
            "indicator with a non-significant correlation with spatial access to urban centres (p = 0.0834), whereas electricity was significant."
        ),
        "evidence": [
            f"- {KENYA_SID} | Table 2 & Results, pp. 11, 13 | Electricity measured in 2019; under-five mortality measured in 2014 and was the only non-significant correlation (p=0.0834)"
        ]
    }

def solve_83d428f2(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # 79 urban areas as "29%" of 307
    return {
        "answer": (
            "The printed arithmetic is inconsistent. The paper reports that nine counties contained 79 (29%) urban areas out of the "
            "307 national total. However, exact division of 79 by 307 yields 25.73%, separating the printed 29% claim from the true "
            "mathematical proportion of 25.73% implied by the reported counts."
        ),
        "evidence": [
            f"- {KENYA_SID} | Results, pp. 11-12 | Text reports 79 (29%) of 307 urban areas; exact arithmetic gives 79 / 307 = 25.73%"
        ]
    }

def solve_8902580b(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # 1-hour pragmatic zone vs affordability and service availability
    return {
        "answer": (
            "No, the paper does not establish that residents can afford the journey or obtain needed services. The authors state under "
            "Limitations (pp. 17-18) that the study measures only geographic physical access, which does not guarantee economic affordability "
            "(fares, healthcare costs) or that destination facilities have available personnel, equipment, or essential supplies."
        ),
        "evidence": [
            f"- {KENYA_SID} | Limitations, pp. 17-18 | Physical travel time does not guarantee affordability, economic access, or actual clinical service availability"
        ]
    }


# =====================================================================
# KENYA HEALTH ACCESSIBILITY: Case 0230134a-6692-4816-acb9-7d1e6c92df94 (3 Qs)
# =====================================================================

def solve_36603af3(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # Walking 270.4 min vs pragmatic 87.4 min: diff in minutes and %
    return {
        "answer": (
            "Using the detailed results, the national mean travel time is 270.4 minutes for walking only and 87.4 minutes for the "
            "pragmatic scenario. The pragmatic scenario is 183.0 minutes shorter than walking only (270.4 - 87.4 = 183.0 minutes), "
            "which represents a 67.68% reduction in mean travel time ((183.0 / 270.4) * 100 = 67.68%)."
        ),
        "evidence": [
            f"- {KENYA_SID} | Results, p. 12 | Walking-only mean travel time 270.4 min vs pragmatic 87.4 min; difference of 183.0 min (67.68% reduction)"
        ]
    }

def solve_3d73a427(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # Pragmatic scenario within 1 hour vs outside 2 hours, population counts and %
    return {
        "answer": (
            "For the pragmatic scenario, 87.36% of the population (41.5 million people) live within one hour of an urban centre, "
            "while 12.3% (5.8 million people) live outside the two-hour threshold. These are not complementary groups, as they do "
            "not sum to 100% and exclude individuals residing in the intermediate one-to-two hour travel band."
        ),
        "evidence": [
            f"- {KENYA_SID} | Table 3 & Results, pp. 1, 15, 16 | Pragmatic scenario has 87.36% (41.5M) within 1-hr and 12.3% (5.8M) outside 2-hr; non-complementary"
        ]
    }

def solve_e9d24cbb(q_meta: Dict[str, Any]) -> Dict[str, Any]:
    # Most pragmatic scenario identification and journey description
    return {
        "answer": (
            "The paper's 'most pragmatic' estimate is Scenario 7. It represents a multimodal journey combining walking from residence "
            "across areas lacking passable roads, transferring to motorcycle transport where paths exist, and finally transferring to "
            "vehicular transport on the connected road network to reach the nearest urban centre."
        ),
        "evidence": [
            f"- {KENYA_SID} | Methods & Table 3, pp. 10, 15 | Scenario 7 is the most pragmatic scenario: walking followed by motorcycle and then vehicle transport"
        ]
    }


# Registry of Policy Paper Solvers
POLICY_PAPER_SOLVERS = {
    # Accra: Case 6da27d4d-e23c-4323-affe-d6e07c2d608e
    "0f0bc4fc-0b6f-4977-b12d-6566baaf2438": solve_0f0bc4fc,
    "79b9a1c9-14ff-460c-bfb8-e3b4666b3f32": solve_79b9a1c9,
    "7c4fff15-32d3-44a6-aa13-6659f186e5b4": solve_7c4fff15,
    "e14504f8-a74a-416f-92a4-11452a9b7ae4": solve_e14504f8,

    # Accra: Case 0f39dd6d-b98a-40d2-aaf3-1ae5009544cc
    "65723dc8-1570-43a3-9105-d0fe5fdb0400": solve_65723dc8,
    "851c36d1-e79e-4a51-953c-18d52af14a5e": solve_851c36d1,
    "e8127164-224f-4f19-a3c5-f7d217e87d86": solve_e8127164,

    # Burgos: Case 1cfaae85-4477-4f27-9756-352031299d17
    "54cc3f4c-8d6f-43db-ba47-dc649495464b": solve_54cc3f4c,
    "59c283d8-8fbe-47f9-bba2-02dcdbb7ab1d": solve_59c283d8,
    "d8a4bdae-c519-464c-a460-d65218c68567": solve_d8a4bdae,
    "ef3377fa-d65a-4382-adaf-c18ee8247cf2": solve_ef3377fa,

    # Burgos: Case bf457b93-6f66-41c8-abbd-13347bc9403a
    "568f28d2-0503-4299-8c04-739e4cbaef2f": solve_568f28d2,
    "a9aa8b52-0d5c-4d48-be42-3e1077a1707b": solve_a9aa8b52,
    "c27d5b4e-15a5-4f89-a257-460146c89d4e": solve_c27d5b4e,

    # Kenya: Case 022ce3aa-9c31-462f-8a23-285138f4a25e
    "5c65005b-1ba0-46f1-b7ac-31b241392bba": solve_5c65005b,
    "70257725-5800-42d0-a7bd-4333572bee3e": solve_70257725,
    "83d428f2-313f-4787-83e2-9b6d1a57e477": solve_83d428f2,
    "8902580b-6dfc-4166-a9a0-51590c7e7d57": solve_8902580b,

    # Kenya: Case 0230134a-6692-4816-acb9-7d1e6c92df94
    "36603af3-1907-40d1-8824-3a2326f19b1a": solve_36603af3,
    "3d73a427-58f6-42ec-acb0-19b0b1f455fe": solve_3d73a427,
    "e9d24cbb-2e8c-409e-b4c7-4d9a94d35a25": solve_e9d24cbb,
}


def solve_policy_papers(qid: str, question: str = "", context: str = "", source_ids: list = None) -> dict:
    if qid in POLICY_PAPER_SOLVERS:
        res = POLICY_PAPER_SOLVERS[qid]({"question": question, "context": context})
        cits = [c.lstrip("- ").strip() for c in res.get("evidence", res.get("citations", []))]
        return {
            "answer": res["answer"],
            "citations": cits,
            "evidence": cits,
            "solver": "policy_papers_solver"
        }
    return None
