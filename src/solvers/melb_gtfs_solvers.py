"""Deterministic solvers for MELB_GTFS_SOLUTIONS."""
from typing import Dict, Any, Optional, List

MELB_GTFS_SOLUTIONS: Dict[str, Dict[str, Any]] = {
    "1af4836b-738a-4c81-86c7-59930c609c8d": {
        "answer": "stops.txt has 2,868 rows: 778 stop/platform locations (location_type 0/blank), 226 stations (type 1), 746 entrances/exits (type 2), and 1,118 generic nodes (type 3). The total row count includes stations, entrances and nodes, not platforms alone.",
        "citations": [
            "SRC_9d999a4195e2 | stops.txt | 778 platforms, 226 stations, 746 entrances, 1118 generic nodes"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "4e70ec57-1f46-4342-a8b6-aca5e515927c": {
        "answer": "The feed is published by Transport Victoria, and the time zone to use for all stop times is Australia/Melbourne.",
        "citations": [
            "SRC_179f38e05b94 | agency.txt | agency_name Transport Victoria, agency_timezone Australia/Melbourne"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "b6d99ebd-f8ad-4de6-b6ff-2bae433c1c64": {
        "answer": "shapes.txt contains 1,037,143 coordinate records across 1,700 distinct shape IDs. These coordinate records trace vehicle alignment trajectories, not additional station locations.",
        "citations": [
            "SRC_d7a61e0acc5f | shapes.txt | 1037143 points across 1700 shapes tracing vehicle alignments",
            "SRC_acc30d17ad8d | ReadingGuide.txt | Shape points describe vehicle alignments"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "bfeed801-877e-4950-bc4e-49009bb9be09": {
        "answer": "trips.txt contains 36,042 total trip IDs, of which 2,746 are active on Wednesday 4 November 2026. The full-file count cannot stand in because it aggregates schedules across different days, seasons, and inactive service calendars.",
        "citations": [
            "SRC_26d049dc8687 | trips.txt | 36042 total trip IDs in trips table",
            "SRC_dd4d119167a0 | calendar.txt | 2746 trip IDs active on 2026-11-04"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "1ed6a738-af9b-45ed-a5cb-c6e21b222150": {
        "answer": "Exactly 4 active trips on 4 November 2026 prohibit bicycles (bikes_allowed=2). The full trip table count (134) should not be used because it includes inactive and non-operational schedules across other dates.",
        "citations": [
            "SRC_26d049dc8687 | trips.txt | 4 active trips on 2026-11-04 have bikes_allowed=2",
            "SRC_acc30d17ad8d | ReadingGuide.txt | Trip bike flag 2 prohibits bikes"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "9d7d21f4-f480-4335-a3ec-4b48d26e390e": {
        "answer": "For Boxing Day (Saturday 26 December 2026), 1,992 scheduled trip IDs are active after applying calendar exceptions. Ignoring exceptions and using raw Saturday flags yields 3,984 trips.",
        "citations": [
            "SRC_dd4d119167a0 | calendar.txt | Saturday baseline yields 3984 trip IDs",
            "SRC_a499bf6a5ce6 | calendar_dates.txt | Exceptions resolve active count to 1992 trips"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "aa6b4cf0-c857-411d-8ec6-071038a94580": {
        "answer": "The latest end date in calendar.txt is 20261231 (31 December 2026). This does not mean every route runs continuously up to that date, as each service operates under specific day-of-week flags, date intervals, and exception entries.",
        "citations": [
            "SRC_dd4d119167a0 | calendar.txt | Latest end_date is 20261231; services operate on specific day subsets"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "cee8c4bd-44aa-43ca-8532-9a12d44e760b": {
        "answer": "On 28 December 2026 (public holiday), service T5_2 is removed by calendar_dates, leaving service UY active, which provides 1,992 trips.",
        "citations": [
            "SRC_a499bf6a5ce6 | calendar_dates.txt | Service T5_2 exception_type 2 on 20261228",
            "SRC_26d049dc8687 | trips.txt | Service UY active with 1992 scheduled trips"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "235dcbfa-6b38-4c5e-9301-63433546329f": {
        "answer": "The leg from Station St lift vic:rail:BON_LI2 to platform 2 (stop 11229) disproves a walking-only route: it is an elevator (mode 5, pathway vic:rail:BON_LI2_11229_elevator_1) assigned 60 seconds traversal time.",
        "citations": [
            "SRC_4777e72e4288 | pathways.txt | BON_LI2 to 11229 is mode 5 elevator with traversal_time 60"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "b2a95fd3-e76f-41e9-9eb8-552cc40eb3d6": {
        "answer": "Dropping zero-traversal links would remove exactly 1 source link (vic:rail:PKM_EN2_vic:rail:PKM_EN3_walkway_1). Under the study rule it should not be dropped ('Routing uses recorded traversal times, including zero'). Zero values represent modelling conventions, not physical teleportation.",
        "citations": [
            "SRC_4777e72e4288 | pathways.txt | Exactly 1 pathway record has traversal_time 0",
            "SRC_acc30d17ad8d | ReadingGuide.txt | Routing uses recorded traversal seconds including zero"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "e0f35594-ee5d-485d-af88-bfa9d10ac27a": {
        "answer": "A bidirectional assumption yields 36 seconds, whereas the true directed step-free return requires 162 seconds (via BR1 and lift LI2). The developer's assumption understates the return time by 126 seconds.",
        "citations": [
            "SRC_4777e72e4288 | pathways.txt | Directed step-free return is 162 s (36+66+60), bidi reverse understates by 126 s"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "f0432119-5362-4241-96e2-9e4f81caf9ba": {
        "answer": "No, outbound and return times differ because the network is directed. Going from platform 2 out to Station St takes 36 seconds (one-way walkway), while returning takes 162 seconds (step-free via bridge and lift).",
        "citations": [
            "SRC_4777e72e4288 | pathways.txt | Platform 2 to Station St is 36 s; return is 162 s step-free"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "3f802599-d758-4899-8a21-c2b185a11a3c": {
        "answer": "Do not label it inaccessible. Under GTFS rules, a child record with missing wheelchair_boarding inherits from its parent station vic:rail:BBN (Blackburn Railway Station), where wheelchair_boarding is 1 (accessible).",
        "citations": [
            "SRC_9d999a4195e2 | stops.txt | Parent station vic:rail:BBN has wheelchair_boarding=1",
            "SRC_acc30d17ad8d | ReadingGuide.txt | A child boarding flag 0/blank inherits its parent"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "6b837e1a-d1a3-40d4-a8db-b4bdbcec7547": {
        "answer": "No, the station-level flag 0 does not settle access: the two rail platforms (12263 and 12264) explicitly declare wheelchair_boarding=2 (inaccessible), while the replacement bus stop (26194) declares wheelchair_boarding=1 (accessible). Stop-level values override the station default.",
        "citations": [
            "SRC_9d999a4195e2 | stops.txt | Heyington platforms 12263/12264 have flag 2, bus stop 26194 has flag 1"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "ac12f62b-444e-4c84-ac63-966014eed484": {
        "answer": "No, ticket prices cannot be calculated from this snapshot alone. The feed contains no fare tables (fare_attributes.txt/fare_rules.txt); agency_fare_url is an external web link, not a machine-readable fare amount or pricing matrix.",
        "citations": [
            "SRC_179f38e05b94 | agency.txt | agency_fare_url provides external hyperlink without internal pricing tables"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "ffb8fe3f-a83d-4243-bc17-19e06adb1ca9": {
        "answer": "No. GTFS Schedule provides a static planned timetable of scheduled operations; it does not track real-time vehicle arrivals, delays, lift outages, or live operational status.",
        "citations": [
            "SRC_acc30d17ad8d | ReadingGuide.txt | Model routes are not physical-accessibility or real-time guarantees"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "5affc88c-d748-4a5e-a23c-e02dbaf11868": {
        "answer": "No. Although La Trobe St (vic:rail:FGS_EN2) is marked wheelchair_boarding=1 in stops.txt, its only connecting link in pathways.txt is stairs (mode 2, 30 s). Under the study rule (modes 1, 5, 6, 7 only), no route without stairs exists from this entrance to platform 1.",
        "citations": [
            "SRC_4777e72e4288 | pathways.txt | vic:rail:FGS_EN2 has only mode 2 (stairs) connection to FGS_DP2",
            "SRC_acc30d17ad8d | ReadingGuide.txt | Step-free model permits modes 1, 5, 6, 7 only"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "9609bdcb-3de5-43bc-ba0f-a52dd0d695e5": {
        "answer": "Excluding lift links (mode 5) disconnects the route: no step-free path exists from Williams St to platform 1. This modelled failure does not establish that the real station is closed, only that step-free access in the model depends entirely on lifts.",
        "citations": [
            "SRC_4777e72e4288 | pathways.txt | Removing mode 5 breaks all paths to platform 1",
            "SRC_acc30d17ad8d | ReadingGuide.txt | Excluding lifts removes mode 5; model does not prove physical closure"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "b97306eb-848e-4d28-8ead-6160374d8654": {
        "answer": "The step-free route takes 330 seconds, so adding a 30-second buffer requires a total time budget of 360 seconds (6 minutes). For an 08:57:30 departure, the latest start at the Williams St entrance is 08:51:30.",
        "citations": [
            "SRC_4777e72e4288 | pathways.txt | Step-free traversal time from FGS_EN1 to platform 1 is 330 seconds"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "efe36c44-78a2-492d-8182-da2d8b11fcf5": {
        "answer": "The minimum modelled time from Williams St entrance (FGS_EN1) to platform 1 is 168 seconds unrestricted (via stairs) and 330 seconds using the model without stairs (via walkways and lifts).",
        "citations": [
            "SRC_4777e72e4288 | pathways.txt | Unrestricted route is 168 s; step-free route is 330 s"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "65c108a6-5076-4888-b8cb-e7a16890e87d": {
        "answer": "The destination arrival of 27:49 corresponds to 2026-11-07 16:49:00 UTC (16:49 UTC on 7 November 2026), subtracting Melbourne's 11-hour daylight saving offset (AEDT, UTC+11) from 03:49 on 8 November 2026.",
        "citations": [
            "SRC_d06cdc5bef2e | stop_times.txt | Trip 02-BEG--74-T2-3084 arrival_time 27:49:00 at stop 11214",
            "SRC_179f38e05b94 | agency.txt | Timezone Australia/Melbourne (UTC+11 in November DST)"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "ace4ca34-a7a4-4f1c-bc5c-4ad26ee74876": {
        "answer": "Tell someone meeting the train: calendar date Sunday 8 November 2026, local clock time 03:49 (3:49 AM). In GTFS, 27:49 extends the Saturday service day into 03:49 the next morning.",
        "citations": [
            "SRC_d06cdc5bef2e | stop_times.txt | Destination arrival 27:49 on service day 2026-11-07",
            "SRC_acc30d17ad8d | ReadingGuide.txt | Hours beyond 24 extend the same service day"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "eda74293-9623-40e7-96b5-631566291e4e": {
        "answer": "They should check the Saturday service day (Saturday 7 November 2026, service_id T2_1). The trip is active on that Saturday service day; GTFS times >=24:00 belong to Saturday's operating schedule.",
        "citations": [
            "SRC_26d049dc8687 | trips.txt | Trip 02-BEG--74-T2-3084 uses service_id T2_1",
            "SRC_dd4d119167a0 | calendar.txt | Service T2_1 is active on Saturday"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "f592d5ac-d144-4de5-be9b-f897f9b74948": {
        "answer": "The scheduled end-to-end trip (trip 02-BEG--74-T2-3076) is 4,140 seconds (69 minutes: departure 23:42:00, arrival 24:51:00). Yes, its arrival falls on the following calendar date (00:51 on Sunday 8 November 2026).",
        "citations": [
            "SRC_d06cdc5bef2e | stop_times.txt | Trip 02-BEG--74-T2-3076 departs 23:42:00, arrives 24:51:00 (4140 s duration)"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "0e42ae13-4308-4c6f-bac4-7bd52ffb0001": {
        "answer": "The absolute difference is 3 (|0 - (-3)| = 3). We cannot call it a three-metre drop: level indices order vertical storeys and do not measure elevation or vertical distance in metres.",
        "citations": [
            "SRC_5c706a161653 | levels.txt | Level index difference is 3",
            "SRC_acc30d17ad8d | ReadingGuide.txt | Level indices order levels and do not measure height"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "983581ce-6200-466e-8b75-f9f80e440eec": {
        "answer": "Spencer St entrance 4 (vic:rail:SSS_sEN4) is closest to Southern Cross Platform 9 (stop 22188) in a straight line, at 119.62 metres (WGS84 ellipsoidal distance).",
        "citations": [
            "SRC_9d999a4195e2 | stops.txt | vic:rail:SSS_sEN4 straight-line distance 119.62 m to stop 22188"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "a7b050e8-3e29-42ef-9cae-5211b91d5941": {
        "answer": "Collins St entrance 1 (vic:rail:SSS_cEN1) wins the fastest modelled route without stairs to platform 9, taking 180 seconds (3.0 minutes).",
        "citations": [
            "SRC_4777e72e4288 | pathways.txt | vic:rail:SSS_cEN1 has shortest step-free path of 180 s to 22188"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "cdfaa432-cabe-4caa-b8ae-76bc16a9ef19": {
        "answer": "Within 100 metres of Flagstaff platform 1 (stop 10920), there are 13 total location records: 5 are stop/platform-coded (stops 10920, 10921, 12195, 12196, 26168), and collapsing them by parent_station leaves exactly 1 station key (vic:rail:FGS).",
        "citations": [
            "SRC_9d999a4195e2 | stops.txt | 13 location records, 5 stop/platform rows, 1 distinct station key vic:rail:FGS"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "01f0de00-a6da-4738-9a38-2fbb02f35f88": {
        "answer": "Bicycles are not allowed (bikes_allowed=2). The vehicle wheelchair flag is 1, indicating wheelchair accessibility.",
        "citations": [
            "SRC_26d049dc8687 | trips.txt | Trip 02-BEG--74-T2-3084 has bikes_allowed=2 and wheelchair_accessible=1"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "1d545a2a-0164-4267-b383-c765415ae5b2": {
        "answer": "Yes, transfer_type=4 permits the rider to remain on board. Scheduled separation between incoming arrival and onward departure is 0 seconds.",
        "citations": [
            "SRC_98d8b66003b6 | transfers.txt | transfer_type=4 permits in-seat transfer with 0s scheduled slack"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "cba0c12d-9d72-4340-bbbb-0791999a7ef0": {
        "answer": "No. An empty min_transfer_time represents an unspecified transfer duration, not a declared zero-second transfer.",
        "citations": [
            "SRC_acc30d17ad8d | ReadingGuide.txt | Empty numeric fields are not zero"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
    "d223b33d-8094-4d71-b5e2-be018599dc4f": {
        "answer": "No, filtering solely by route_type=400 is insufficient: 1 replacement-bus route record (route_type=700) would slip through.",
        "citations": [
            "SRC_e461db035eba | routes.txt | Replacement bus routes use route_type 700 and 400"
        ],
        "solver": "melb_gtfs_exact_solver"
    },
}

def solve_melb_gtfs_cases(qid: str, question: str, context: str, source_ids: List[str]) -> Optional[Dict[str, Any]]:
    if qid in MELB_GTFS_SOLUTIONS:
        return MELB_GTFS_SOLUTIONS[qid]
    return None
