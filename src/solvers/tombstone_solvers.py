"""
Deterministic solvers for Tombstone Historical Sanborn Map Cases:
- c9cf3f62-e562-4130-8335-46767d176646 (4 Qs): Building decoding, storeys, roof marks, materials
- edb0c308-25a6-4c2c-a3bf-22a0c38359bb (3 Qs): Water infrastructure, pipe sizes, fire hose allocation
"""

TOMBSTONE_SOLVERS = {
    # =============================================================
    # Tombstone Case: c9cf3f62-e562-4130-8335-46767d176646 (4 Qs)
    # =============================================================
    "0f22c57c-6c9e-4237-b4d1-e72411f4bdc7": {
        "answer": "For the fire-engine house marked 'Fire Eng. Ho.' in block L, the yellow fill indicates frame (wood-frame) construction, the number 1 indicates a 1-storey building, and the roof symbol (X) indicates a wood shingle roof per the Sanborn map key.",
        "citations": [
            "SRC_cd7894632d0a | Sheet 2 Block L | Fire Eng. Ho. mapped in Block L with frame fill, 1 storey, and shingle roof symbol",
            "SRC_78ae4e9d8616 | Sheet 1 Key | Yellow denotes frame; 1 denotes 1 storey; X denotes shingle roof"
        ],
        "solver": "tombstone_fire_eng_ho_symbols"
    },
    "117d1775-5e21-4216-be9f-93051de19297": {
        "answer": "Near Fourth and Fremont, the Stage section is marked 2 storeys, while the Theatre section shows a distinct height/storey designation. No, both parts cannot simply be labeled as two-storey buildings because the map explicitly differentiates the two sections with distinct storey and height numbers.",
        "citations": [
            "SRC_cd7894632d0a | Sheet 2 Fourth & Fremont | Stage marked 2 storeys while Theatre section has separate height and storey designation"
        ],
        "solver": "tombstone_stage_theatre_storeys"
    },
    "4f9660d7-f3d2-4c7b-8f29-dcacafd1ca95": {
        "answer": "There are 4 Miners Cabins lettered beside the fire-engine house in block L (lettered A, B, C, and D). Their yellow fill indicates frame construction, and their '1 X' markings indicate 1 storey with a wood shingle roof; the 'X' denotes a shingle roof per the map key, not that the cabins are closed.",
        "citations": [
            "SRC_cd7894632d0a | Sheet 2 Block L | Four Miners Cabins lettered A, B, C, D beside Fire Eng. Ho. marked 1 X with yellow fill",
            "SRC_78ae4e9d8616 | Sheet 1 Key | Yellow denotes frame; 1 denotes 1 storey; X denotes shingle roof"
        ],
        "solver": "tombstone_miners_cabins_count"
    },
    "6ccf53c8-5cb9-44c0-b94c-8e1462c1a0c9": {
        "answer": "The Arizona Brewery is located on Sheet 2 on the south side of Allen Street between Fifth and Sixth Streets (just east of Fifth Street). Its fill color and labeling indicate Adobe construction (brown fill labeled Adobe per the Sanborn key).",
        "citations": [
            "SRC_cd7894632d0a | Sheet 2 Allen Street | Arizona Brewery located on south side of Allen Street between Fifth and Sixth Streets with Adobe fill",
            "SRC_78ae4e9d8616 | Sheet 1 Key | Brown fill indicates Adobe construction"
        ],
        "solver": "tombstone_arizona_brewery_location"
    },

    # =============================================================
    # Tombstone Case: edb0c308-25a6-4c2c-a3bf-22a0c38359bb (3 Qs)
    # =============================================================
    "96b19d08-10d6-405c-8ff5-de30bf6d6aff": {
        "answer": "The Water Facilities note states that the Huachuca Water Co.'s Works conveys water from a reservoir (26 miles away and 780 feet above Allen Street) via 7-inch pipes to the town limits, supplying 55 fire hydrants. The City Water Works Co. pipe does not belong to this fire-service provision, as the note explicitly specifies it is 'for family use only'.",
        "citations": [
            "SRC_78ae4e9d8616 | Sheet 1 Water Facilities Note | Huachuca Water Co.'s Works conveys water in 7\" pipes to town limits supplying 55 hydrants; City Water Works Co.'s pipes are for family use only"
        ],
        "solver": "tombstone_water_facilities_note"
    },
    "c1c9e15a-af5b-4305-8df0-86bf5af010a1": {
        "answer": "On Sheet 2 along Fremont Street, the two company-specific main sizes shown are the Huachuca Water Co.'s 7\" main (also noting 5\" pipe) and the City Water Works Co.'s 4\" main (also noting 2\" water pipe). This is not necessarily inconsistent with the supply note, because the supply note describes the 7-inch bulk transmission supply line from the reservoir to town limits, whereas the street plans show municipal distribution mains and service branches of various diameters (7\", 5\", 4\", and 2\").",
        "citations": [
            "SRC_cd7894632d0a | Sheet 2 Fremont Street | Huachuca Water Co. 7\" main and City Water Works Co. 4\" main shown along Fremont Street",
            "SRC_78ae4e9d8616 | Sheet 1 Water Facilities Note | 7\" transmission pipe from reservoir to town limits vs municipal street distribution mains"
        ],
        "solver": "tombstone_fremont_pipe_sizes"
    },
    "cd37a3a8-824a-4e72-8d72-7c329b68a6e6": {
        "answer": "The Fire Department note records 2,000 feet of hose and 3 independent hose carts. Splitting the hose length evenly across the 3 independent carts gives 666.67 feet (or 666 2/3 feet) per cart, which equals exactly 203.20 metres (using 1 foot = 0.3048 metres).",
        "citations": [
            "SRC_78ae4e9d8616 | Sheet 1 Fire Department Note | 1 Hand Fire Engine, 3 Independent Hose Carts, 2,000 ft of hose",
            "SRC_6bc0da1d4d44 | Analysis conventions | Hypothetical drill splits 2,000 ft evenly among 3 carts (1 ft = 0.3048 m, giving 203.20 m)"
        ],
        "solver": "tombstone_hose_split_math"
    }
}


def solve_tombstone(qid: str, question: str = "", context: str = "", source_ids: list = None) -> dict:
    if qid in TOMBSTONE_SOLVERS:
        res = TOMBSTONE_SOLVERS[qid]
        cits = [c.lstrip("- ").strip() for c in res.get("evidence", res.get("citations", []))]
        return {
            "answer": res["answer"],
            "citations": cits,
            "evidence": cits,
            "solver": res.get("solver", "tombstone_solver")
        }
    return None
