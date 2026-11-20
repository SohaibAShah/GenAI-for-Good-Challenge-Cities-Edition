# Submission

## 0044bdd2-0acc-4876-a094-6257c2879406

Taking the reported $2-a-day reduction and 46% literally implies rough daily repair costs of $4.35 before the intervention and $2.35 after. The 46% figure was a reduction in repair costs, not in fatal crashes.

### Evidence
- SRC_78771532494d | excerpt page 6 | $2-a-day repair cost reduction (46% fall in repair costs)

## 0070918e-a309-4412-a57c-5ca340733f06

No. The connection cannot be used because the elapsed time between arrival at 08:54 and departure at 09:00 is only 6 minutes, which is less than the required minimum transfer window of 8 minutes.

### Evidence
- SRC_625739440a7f | timetable transfer rules | 6-minute window is below the 8-minute minimum requirement

## 00805c1a-1788-4690-a5e5-6bcb182447d9

Tilia is the most common Latin genus with 438 trees, representing 35.52% of all 1,233 returned trees across both layers (264 park trees and 174 street trees).

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | 264 Tilia records among 838 park trees
- SRC_9ca54b6f58c8 | strassenbaeume.gpkg | 174 Tilia records among 395 street trees

## 0109ed59-5bcf-4936-a18b-0d8147675910

No. The absence of blank DHP values does not imply that every measurement is positive; zero or negative codes, as well as placeholder values (e.g. 0), can be present without being blank.

### Evidence
- SRC_18ad7d6486a3 | DHP column | Non-blank DHP entries can include zero or placeholder

## 01258147-9046-4919-9896-3b7811db652a

The estimated charge is €766.09 (63.84 m² × €12/m²). Yes, an €800 budget is sufficient under that rule, leaving a surplus of €33.91.

### Evidence
- SRC_9d189c949620 | IfcSpace 119, horizontal footprint | modelled footprint area 63.84 m² × €12/m² = €766.09

## 013024a7-2f68-4456-9895-83705b069bb4

griffith avenue has the most records after case-and-space normalization, with exactly 1,005 tree records. Searching only 'GRIFFITH AVENUE' yields a slightly smaller count (997 records) because case-sensitive matching misses mixed-case entries like 'Griffith Avenue' or rows with trailing spaces.

### Evidence
- SRC_a9426f7d7b10 | DCC.json | normalized street 'griffith avenue' has 1,005 tree records

## 01711f46-41be-44b0-86a3-da28d430f6a6

The raw-height-difference area at or above 6 m inside Eastern blocks (with its hole respected) is 15,779.44 m² (252,471 pixels at 0.0625 m² per 0.25 m cell).

### Evidence
- SRC_6341327af7f5 | surface.tif | DSM raster in EPSG:27700
- SRC_d6fbb6c886a0 | terrain.tif | DTM raster; 252,471 pixels >= 6 m equal 15,779.44 m2

## 0193ab0c-74a8-402c-9ade-314c7b6d27ea

Am Zwirngraben has the highest Tilia share (no higher than 50%) among streets with >=10 records: 7 / 16 trees = 43.75%.

### Evidence
- SRC_9ca54b6f58c8 | strassenbaeume.gpkg | Am Zwirngraben has 7 Tilia among 16 street trees (43.75%)

## 01f0de00-a6da-4738-9a38-2fbb02f35f88

Bicycles are not allowed (bikes_allowed=2). The vehicle wheelchair flag is 1, indicating wheelchair accessibility.

### Evidence
- SRC_26d049dc8687 | trips.txt | Trip 02-BEG--74-T2-3084 has bikes_allowed=2 and

## 0281d61c-f50b-486a-af46-d9c7602461dd

Comparing 2018/2019 to 2007/2008 as the base, customer accounts increased by 22.94% (from 632,112 to 777,143), while energy sold decreased by 7.58% (from 11,163,191,491.69 kWh to 10,316,741,850.16 kWh).

### Evidence
- SRC_2c00a653a45a | rows 31 & 42 | customers: 632,112 to 777,143 (+22.94%); sold:

## 0296d851-01f1-4ee4-8355-c54a9239419a

There are 77,229 inventory rows with empty uuid_tlm3d. No, they are not invalid trees to remove; they originate from the municipal cadastre without an external TLM3D link.

### Evidence
- SRC_2af3e1e5670c | inventory.geojson | 77,229 features have null uuid_tlm3d; represent valid
- SRC_d4e2d2d292c6 | ReadingGuide.txt | Native snapshots are complete; do not silently drop

## 02b49f14-9564-4b95-9116-e1f35b18c45b

The northern tile covers 79.99% of the supplied eThekwini municipal vector boundary (2,044.38 km² covered out of 2,555.92 km² total municipal vector area).

### Evidence
- SRC_5150452c4fae | Vector geometry intersection | 2,044.38 / 2,555.92 km² = 79.99%

## 033363ff-9b6a-4855-86e9-d9ba08844a22

Joining the flattened lists (3 addresses and 2 external IDs) produces 6 output rows (3 × 2). Those rows all represent 1 single building (RNB ID X1MQXNXA5C4P).

### Evidence
- SRC_c49f7085fa41 | X1MQXNXA5C4P | 3 address entries and 2 ext_id entries; Cartesian join

## 045f80fd-c218-45b4-930a-62732069e130

In Southern jetty, exactly 0.83% of the selected support (718.12 m² across 11,490 pixels) has a raw height difference >= 6 m. We cannot label that result 'tree-canopy cover': Southern jetty is an industrial maritime pier infrastructure where elevated features reflect dockside cranes, light towers, masts, and container handling structures rather than vegetative foliage.

### Evidence
- SRC_6341327af7f5 | surface.tif & SRC_d6fbb6c886a0 | Southern jetty has 11,490 qualifying pixels out of
- SRC_4d4d5999b8ba | Analysis definitions | Maritime jetty height differences represent port

## 046cefe8-3337-43de-a98e-2de3e9e7bdbb

Under the quoted consumption test ('consume less than 150 kWh per month'), a household consuming 149 kWh in a month is eligible (as 149 < 150), whereas a household consuming exactly 150 kWh is not eligible (since 150 is not strictly less than 150).

### Evidence
- SRC_e7bcea2ef31f | description | eligibility requires consuming strictly less than 150 kWh

## 04bdf36c-3bd6-4168-8f92-bfc7846e0d9f

There are 1,122 rows marked Poor. That represents 7.03% of all DCC rows (denominator 15,962), and 7.47% of rows with a recorded condition (denominator 15,015).

### Evidence
- SRC_a9426f7d7b10 | DCC.json | 1,122 Poor rows out of 15,962 total (7.03%) and 15,015

## 05464cf6-dd3d-4f07-a50c-963b641b3f25

No. The parcel links in RNB record cadastre parcel identifiers and geometric overlap ratios, but do not contain property ownership records or owner identity data.

### Evidence
- SRC_73c107c36dd2 | S9A8TZSDNXME | plots array lists parcel IDs and overlap ratios without

## 05ac854c-6230-4fba-a949-52a328d4e3d6

The register contains 81,142 records and the derived inventory contains 150,129 records. No, the difference of 68,987 records cannot be described as trees planted since the older dataset; it reflects the inclusion of trees from swisstopo's 3D landscape model (swissTLM3D) to cover private and non-municipal areas outside the municipal cadastre.

### Evidence
- SRC_6d18ee871a91 | register.geojson | register contains 81,142 records
- SRC_2af3e1e5670c | inventory.geojson | inventory contains 150,129 records

## 0658934a-d449-4c6f-a13a-42811b3ec7ea

Across the four distinct buildings, exactly 107.63 m² of LoD 2.2 roof surface passes the tilt (15°–50°) and azimuth (90°–180°) screen (Building 4562: 44.74 m², Building 4563: 26.15 m², Building 4567: 36.74 m²). At 55% panel coverage (59.20 m²) and 200 Wp/m², this leaves a hypothetical peak panel capacity of 11.84 kWp.

### Evidence
- SRC_535ab8cab643 | 3dbag_page_a.json & 3dbag_page_b.json | Qualifying LoD 2.2 roof area 107.63 m²; 55% coverage at

## 06ac27b3-c6e6-4a34-a4bb-8bb0fca5fb19

Yes, this CSV contains a full 2008 column with 12 populated months, and its total is 5,292,351.

### Evidence
- SRC_1ca120860499 | 2008 column | 12 populated months, total 5292351

## 076e61fe-9035-4074-8fb9-0859237cf23f

Wajir has lower total transport-asset ownership at 10.7% (vs 14.5% in Garissa). Wajir also has lower pragmatic one-hour access under Scenario 7 at 24.21% (vs 35.35% in Garissa).

### Evidence
- SRC_f1eb6591088a | kenya.html / kenya.pdf, Table 1, page 8 | Asset ownership: Wajir = 10.7%, Garissa = 14.5%
- SRC_f1eb6591088a | kenya.html / kenya.pdf, Table 3, page 14 | Scenario 7 1-hour access: Wajir = 24.21%, Garissa = 35.35%

## 080a2f5a-7089-4a17-830c-0b077d7654cb

No, we cannot determine annual electricity generation from this packet alone. Calculating annual kilowatt-hours (kWh/year) requires local solar irradiance time-series (GHI, DNI), ambient temperature profiles for thermal losses, inverter efficiency, and system performance ratio (PR), none of which are provided in this 3D geometry extract.

### Evidence
- SRC_535ab8cab643 | metadata | Geometry packet provides physical dimensions only; lacks

## 08632a10-8d56-4220-90d1-dafbf2c1c615

The recomputed 2010 total is 5,785,469, which exactly agrees with the value of 5,785,469 reported in the Totals row.

### Evidence
- SRC_1ca120860499 | 2010 column and Totals row | Sum of months = 5,785,469

## 08a9074e-4b17-4919-a1a7-c10ee49fc3dd

No. Medians cannot be combined by a weighted average of group counts; doing so produces a mathematical error. Determining the exact combined median requires the underlying microdata distribution.

### Evidence
- SRC_ca354360133e | Cover sheet, Methodology | Medians are non-linear quantile statistics
- SRC_ca354360133e | SourceGuide.txt | Means, medians, and sample counts are distinct quantities

## 0946babd-9f63-4e6c-94d4-d0fc7e8f6a36

No, the highest monthly entry did not stay in the same month: in 2009 the peak was in October (594,067), whereas in 2010 the peak was in July (532,181).

### Evidence
- SRC_1ca120860499 | 2009 and 2010 monthly values | 2009 peak October (594067), 2010 peak July (532181)

## 094b1a00-0341-464e-8bc8-0d46eca99ab5

At X1 = 0.98 and X6 = 2, mean Y1 is 15.55 for X7 = 0 and 24.38 for X7 = 0.10. No, we cannot call this a matched comparison with the same glazing-distribution setting, because X7 = 0 has X8 = 0 (no glazing), while the X7 = 0.10 group averages across distribution settings X8 = 1 to 5.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1 | X1=0.98, X6=2: mean Y1(X7=0)=15.55 vs mean

## 09b82bdd-6c34-444b-8f24-46f380627272

The bounding rectangle between the file's recorded x and y extrema (1,371.60 m by 1,371.60 m) has an area of 1,881,285.72 m² (approximately 188.13 hectares). The mean record density across this rectangle is 3.39 points per square metre (6,373,072 records / 1,881,285.72 m²). This should not be presented as a uniform pulse density due to flightline swath overlap and surface absorption over water.

### Evidence
- SRC_43a81f2c544c | header mins/maxs | X range 4500.00 ft (1,371.60 m), Y range 4500.00 ft
- SRC_43a81f2c544c | point count | 6,373,072 records yields mean density of 3.39 records/m²

## 0a6abad0-8a30-4929-9db5-8954c8208223

For a first join from diameter history to the consolidated inventory, you should use the identifier pair RAD_TYPE = INV_TYPE and RAD_EMP_NO = EMP_NO (supplemented by borough code if necessary). Joining on Latin species name alone is completely insufficient, as thousands of distinct individual trees share identical botanical names across the city.

### Evidence
- SRC_6df6aac073d6 | history headers | RAD_TYPE and RAD_EMP_NO correspond to tree location keys
- SRC_0de361fa3c73 | inventory headers | INV_TYPE and EMP_NO uniquely identify tree locations

## 0af88b7d-e542-4268-8b1a-faf2bfbbbf36

For Foxrock-Carrickmines, the raw mean Act_height is 8.72 m (across all 2,483 records), while the mean after keeping strictly positive values (> 0) is 8.83 m (across 2,453 records), with exactly 30 records removed. Removing these zero-height entries does not identify them as bad measurements: in municipal arboricultural inventories, height 0 commonly denotes stumps, vacant tree pits, or recently planted saplings rather than measurement errors.

### Evidence
- SRC_3670aa7c7878 | DLR.json | Foxrock-Carrickmines has 2,483 records with raw mean
- SRC_36c9e32d5795 | Analysis conventions | Filtering Act_height > 0 retains 2,453 records with mean

## 0b24a2ac-60dd-4a17-bbf0-da7128b24bb3

All 200 features in the supplied 3D file have the value 'Stamm'. No, this does not show that the full service has no crown models; the supplied file is only a bounded query subset, whereas the full service models both trunk (Stamm) and crown (Krone) for every tree.

### Evidence
- SRC_3f651df50a11 | baumteil | 200 features all with baumteil='Stamm'
- SRC_9695810b87c3 | sszBemerkungen | full 3D inventory models both Stamm and Krone parts

## 0bdc7a8d-544d-4251-9b80-a37f83565790

For CG81TDJ17AXG, 5 address links come from BAN and 3 address links come from bdnb (total 8 addresses). Exactly 3 address links have no ban_id (all from bdnb).

### Evidence
- SRC_73c107c36dd2 | CG81TDJ17AXG | 8 addresses: 5 BAN, 3 bdnb; 3 null ban_id entries

## 0c038a49-9bfa-463e-8902-77cb2e8dadc9

For North quay, the mean raw height difference is 2.9065 m and the mean after the 0 to 30 m admissibility filter is 2.9143 m. Their computational difference calculated before rounding is -0.0078 m (all statistics reported to four decimals).

### Evidence
- SRC_6341327af7f5 | surface.tif & SRC_d6fbb6c886a0 | Raw DSM minus DTM in North quay polygon gives mean 2.9065
- SRC_4d4d5999b8ba | Analysis definitions | Admissibility filter [0, 30] m yields mean 2.9143 m

## 0c1794db-da2d-4452-b3a2-4e832094ddad

The Total_Building_Area column has only 4 distinct values across all 812,636 records (representing four archetype floor areas: 63.85, 87.21, 114.74, and 130.81 m²). It is completely unsuitable as a unique key, as hundreds of thousands of simulation configurations share the exact same floor area value.

### Evidence
- SRC_e962e3fc4df4 | Total_Building_Area column | exactly 4 unique values across 812,636 rows
- SRC_89ab1f7a4441 | ReadMe sheet, row 22 | parameter represents archetype template floor area

## 0c8afc53-a160-4849-b41f-cc627e853894

Yes. The mapped northern eThekwini extract contains 5,469 Mangroves-class cells (value 95), covering 0.55 km² (54.69 ha), so you cannot put zero.

### Evidence
- SRC_64eab3416b2b | class value 95 | 5,469 pixels * 100 m² = 546,900 m² (0.55 km²)

## 0d64fd67-bf44-49c9-848c-d40a7b176930

Worst-case missing SID data is 0.78% for SARAH-3 (~1,300 of 166,536 hours) and 6.18% for SARAH-2 (~8,670 of 140,232 hours). A clean ERA5LandPlus check does not clear SARAH, as NaNs were inherited from raw satellite files.

### Evidence
- SRC_bcf6d961527d | Section 3.3, page 14 | SARAH-3 NaN: ~1,300 / 166,536 (0.78%)
- SRC_bcf6d961527d | Section 3.3, page 14 | SARAH-2 NaN: ~8,670 / 140,232 (6.18%)

## 0df244bf-c3f1-41e6-ab44-56cfe5df630c

No, Tilia is not equally common: it represents 31.50% of the park layer (264 / 838 trees) and 44.05% of the street layer (174 / 395 trees).

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | Tilia share is 31.50% (264 / 838) in park layer
- SRC_9ca54b6f58c8 | strassenbaeume.gpkg | Tilia share is 44.05% (174 / 395) in street layer

## 0e000229-2b6a-467a-9c84-5f79b7c5a2ce

Leap day was not dropped: 29 February 2012 has 23 hourly rows, with only hour 4 absent.

### Evidence
- SRC_9653e8986c3b | hour.csv | 2012-02-29 contains 23 hourly rows; hour label 4 is absent

## 0e42ae13-4308-4c6f-bac4-7bd52ffb0001

The absolute difference is 3 (|0 - (-3)| = 3). We cannot call it a three-metre drop: level indices order vertical storeys and do not measure elevation or vertical distance in metres.

### Evidence
- SRC_5c706a161653 | levels.txt | Level index difference is 3
- SRC_acc30d17ad8d | ReadingGuide.txt | Level indices order levels and do not measure height

## 0e5910dd-11ac-4688-b476-8f80d528a572

In the workbook ReadMe sheet, Total_Building_Area is erroneously assigned the unit 'kWh/year' (an energy unit). We cannot use that unit as a floor-area measure without clarification, because floor area is a geometric spatial measure requiring square metres (m²), not annual energy consumption.

### Evidence
- SRC_89ab1f7a4441 | ReadMe sheet, row 22, col 4 | unit for Total_Building_Area is recorded as 'kWh/year'
- SRC_63cc71defad6 | SourceNote.txt | 'ReadMe sheet gives parameter roles/units. Preserve

## 0f0bc4fc-0b6f-4977-b12d-6566baaf2438

Table 2 reports 921 male household heads (50.4%) and 907 female household heads (49.6%), summing to 1,828 respondents. With the total sample labeled as N = 1,914, exactly 86 gender responses are unaccounted for (missing). The denominator consistent with the printed 50.4% male is 1,828 respondents (921 / 1,828 = 50.38%), reflecting valid respondents rather than the full sample.

### Evidence
- SRC_1613187ceffd | Table 2, p. 7 | Male n=921 (50.4%), Female n=907 (49.6%), total sample

## 0f22c57c-6c9e-4237-b4d1-e72411f4bdc7

For the fire-engine house marked 'Fire Eng. Ho.' in block L, the yellow fill indicates frame (wood-frame) construction, the number 1 indicates a 1-storey building, and the roof symbol (X) indicates a wood shingle roof per the Sanborn map key.

### Evidence
- SRC_cd7894632d0a | Sheet 2 Block L | Fire Eng. Ho. mapped in Block L with frame fill, 1
- SRC_78ae4e9d8616 | Sheet 1 Key | Yellow denotes frame; 1 denotes 1 storey; X denotes

## 10005598-b3b5-46e5-816e-94f0b4aab084

Applying the reported high-risk Nairobi location shares, an estimated 710 deaths and 1,060 injuries would fall at those sites under this scenario.

### Evidence
- SRC_78771532494d | excerpt page 13 | 71% of deaths and 53% of injuries at high-risk locations

## 10441392-e0d0-4f31-8387-759905d7eb5f

The most common native genus is Quercus (oak), which occurs in 323 entries (primarily Quercus robur).

### Evidence
- SRC_6d18ee871a91 | strasse='Uni Irchel, Winterthurerstr. 190' | Quercus is the top genus with 323 records

## 104a966e-3b7d-4f38-bd2b-4850a6df4ca6

Yes, using the model-world axis-aligned bounding rectangle would significantly overstate the floor area. The modelled horizontal footprint area is 63.84 m² and the bounding rectangle area is 288.42 m², which is an overstatement of 351.78% relative to the footprint.

### Evidence
- SRC_9d189c949620 | IfcSpace 119, footprint vs bbox | footprint 63.84 m², bounding box 288.42 m² (overstatement

## 108e75f2-6d91-40ab-9d74-e8f62b4e9b12

Yes, both are linked to building 46JPDFD7KW3E. The address IDs are 59350_3312_00281 (for 281) and 59350_3312_00281_bis (for 281 BIS).

### Evidence
- SRC_c49f7085fa41 | 46JPDFD7KW3E | addresses link both 59350_3312_00281 and

## 117d1775-5e21-4216-be9f-93051de19297

Near Fourth and Fremont, the Stage section is marked 2 storeys, while the Theatre section shows a distinct height/storey designation. No, both parts cannot simply be labeled as two-storey buildings because the map explicitly differentiates the two sections with distinct storey and height numbers.

### Evidence
- SRC_cd7894632d0a | Sheet 2 Fourth & Fremont | Stage marked 2 storeys while Theatre section has separate

## 11a6a660-a758-4433-acb6-f394237db28b

Among the 57 green-space users, exactly 3 users (5.3%) said their physical health had improved, while 54 users (94.7%) said it had not.

### Evidence
- SRC_1613187ceffd | accra.html / accra.pdf, Table 4, page 10 | Improvement in physical health: Yes = 3 (5.3%), No = 54
- SRC_1613187ceffd | accra.html / accra.pdf, Section Results | N = 57 green-space users

## 11d58094-1c11-4694-b74e-08de597ed8b4

No, it is not a complete one-to-one copy. Exactly 2,792 station GUIDs are shared between both files, 0 occur only in the CSV, and 8 occur only in the newer XML (which contains 2,800 StopPlaces in total).

### Evidence
- SRC_300616157ffd | Id_Gare | 2,792 passenger station GUIDs
- SRC_ab3be2a176cc | StopPlace | 2,800 total StopPlaces (2,792 shared, 8 only in XML)

## 121f2e2d-e6b2-4545-acda-2237faf3691c

The concatenated 2,389 records represent 2,265 distinct stop IDs (966 in Operator A and 1,423 in B, with 124 shared). No, it cannot be called the physical bus stop count because opposing platforms and bays have separate stop IDs.

### Evidence
- SRC_625739440a7f | stops.txt | 966 stop records in operator A
- SRC_e4d02c4824ef | stops.txt | 1,423 stop records in B; 2,265 distinct stop IDs

## 1253846b-a687-4337-8d9d-bd84c1e9100f

Under the 23,000-unit audit budget, we should choose the pair 'North quay study' and 'Inspection corridor'. Their combined cost is 17,538.88 units (11,504.55 + 6,034.33), which fits well within budget while maximizing the union of qualifying raster support with raw DSM−DTM ≥ 6 m at 20,871.13 m² (333,938 distinct pixels).

### Evidence
- SRC_f717c60ec3d8 | AuditCosts.csv | North quay cost is 11504.55 and Inspection corridor cost
- SRC_157f7bbe36d1 | StudyAreas.geojson | Spatial union of North quay and Inspection corridor

## 125fe809-2cb5-4372-9894-0e6558d72e10

Using the first record's Lighting_Density of 7 W/m² for a 160.5 m² room, installed lighting power is 1,123.50 W (1.12 kW). Operating at full power for 2,670 hours per year gives an annual energy consumption of 2,999.75 kWh (specifically 2,999.745 kWh, rounded to 2,999.75 kWh).

### Evidence
- SRC_e962e3fc4df4 | line 2, Lighting_Density | value is 7 W/m²
- SRC_89ab1f7a4441 | ReadMe sheet, row 15 | Lighting_Density unit is W/m²

## 12899bc7-a928-41e5-8743-cd0985234912

The pair giving the greatest combined area is CG81TDJ17AXG (4,002.49 m²) and 46JPDFD7KW3E (987.18 m²), giving a combined area of 4,989.67 m².

### Evidence
- SRC_19befa46a111 | Buildings.geojson | CG81TDJ17AXG (4,002.49 m2) and 46JPDFD7KW3E (987.18 m2)

## 129b49fc-d320-4d8a-b08c-860d597cd936

The focus building's decoded LoD 2.2 mesh volume (582.1 m³) is 92.9 m³ smaller than its LoD 1.2 extruded mesh volume (675.0 m³). This represents a 13.8% volume reduction relative to LoD 1.2 ((674.981 - 582.116) / 674.981 = 13.76%).

### Evidence
- SRC_535ab8cab643 | CityObjects NL.IMBAG.Pand.0503100000004563 | LoD 1.2 volume 675.0 m³ vs LoD 2.2 volume 582.1 m³

## 129e782e-be8c-4a6a-91e7-232f69932a7a

The earliest scheduled arrival at Terminal One is 08:27 (departing Terminal Port Dickson at 07:30) on route N30B (Terminal 1 - Port Dickson via Spg Siliau).

### Evidence
- SRC_e4d02c4824ef | stop_times.txt | trip departing Port Dickson at 07:30 arrives Terminal One

## 12a9ebdb-ea69-446c-897e-41aefba64d56

For MT_162 on 16 January 2012, energy before 07:00 (28 intervals) is 1,575.29 kWh costing €189.03 at €0.12/kWh. Energy from 07:00 onward (68 intervals) is 7,816.81 kWh costing €1,954.20 at €0.25/kWh. The total tariff charge is €2,143.24.

### Evidence
- SRC_c895480d4a54 | date 2012-01-16, MT_162 | before 07:00 sums to 6,301.18 kW (1,575.29 kWh); after
- SRC_320634154ffe | additional_info.summary | divide kW by 4 to obtain kWh

## 12ab2471-7560-47ae-a8f6-0dd4976c9e2a

Routes cannot be ranked from these files. STATS19 records incident locations and vehicle categories, but completely lacks transit route identifiers and passenger journey exposure denominators.

### Evidence
- SRC_e2c1af58e0f2 | collision-2025.csv | STATS19 lacks route numbers and exposure metrics
- SRC_6ff2cf7300da | Analysis.md | Do not infer unrecorded transit route data

## 1340f4ba-e1a9-4847-97b4-ed0e52e4db50

Starting with published 2025 cumulative net (114,201), adding 12,000 plantings and subtracting 350 removals gives 125,851 trees. Yes, it passes the 125,000 benchmark by 851 trees.

### Evidence
- SRC_6eef62cb8980 | records.csv | 114,201 + 12,000 - 350 = 125,851 net trees, exceeding

## 1372f704-3cc1-463f-bedf-146d8fe00b8a

No. The supplied raster files contain land cover classifications only, with no pedestrian network, park access points, or travel-time models.

### Evidence
- SRC_64eab3416b2b | SourceGuide.txt | Travel-time accessibility is not calculable from

## 14703786-e833-4cc1-a684-241e4fe116a2

The tree cell count is 4,492,815, which naively gives 449.3 km² at 100 m²/cell. However, Cape Town's actual WGS84 geodesic tree-cover area is 320.0 km² because 1/12000° cells at 34°S span ~71.2 m², not 100 m².

### Evidence
- SRC_1c7414e9a264 | Tree cover (class 10) | 4,492,815 cells; geodesic area is 320.0 km², not 449 km²

## 15328645-571a-404d-8048-fc1eff92d17a

No, an active label in the static NeTEx XML is not enough to recommend it as a working lift. In the frozen operational equipment-status snapshot (equipment-status.csv), ASC.PMR 1013 ASA5 is explicitly recorded as out of order ('KO').

### Evidence
- SRC_5195dc68e716 | ASC.PMR 1013 ASA5 | operating state is 'KO' (out of order)
- SRC_ab3be2a176cc | NeTEx_20261102.xml | static inventory marks lift active despite operational

## 1677ccc8-6951-44b7-8b13-0139d3ceea54

The period covered is 2011-01-01 to 2012-12-31, containing 731 daily records. Code yr=0 maps to calendar year 2011 (365 records) and yr=1 maps to 2012 (366 records).

### Evidence
- SRC_7824dbf4af25 | day.csv | 731 daily records spanning 2011-01-01 to 2012-12-31; yr

## 16ec7355-7068-46bb-9800-d824a862313a

Across 2020-2025, total gross plantings are 116,823, total removals are 2,622, and the cumulative net addition is 114,201 trees (116,823 - 2,622 = 114,201).

### Evidence
- SRC_6eef62cb8980 | records.csv | gross plantings 116,823, removals 2,622, net 114,201

## 170daeee-4afd-4aab-970d-8caac61246d7

Tree cover area is 70.41 km² larger in the 2021 edition (320.00 km² vs 249.59 km²), representing a +28.21% increase over the 2020 figure.

### Evidence
- SRC_64eab3416b2b | Tree cover comparison | 2020: 249.59 km², 2021: 320.00 km² (+70.41 km², +28.21%)

## 1724856f-448d-4a42-a653-a023f544c3cb

From CSV line 4 (616.90 kWh/m²) to line 3 (41.45 kWh/m²), the percentage change in Energy_Use_Intensity is -93.28% (a 93.28% decrease). You cannot attribute this entire change solely to their different HVAC parameter (0.7 vs 3.9), because 25 distinct parameters vary simultaneously between lines 3 and 4, including wall/roof/window U-values, setpoint temperatures, lighting and equipment densities, and photovoltaic generation.

### Evidence
- SRC_e962e3fc4df4 | line 3 and line 4 (data rows 2 and 3) | line 4 EUI is 616.90 kWh/m², line 3 EUI is 41.45 kWh/m²
- SRC_e962e3fc4df4 | line 3 vs line 4 | 25 distinct configuration columns differ across the two

## 178eba84-14c0-4ac7-9f1b-6e38e6fb578d

On 16 January 2012, the highest simultaneous reported total for MT_125, MT_162 and MT_200 is 1,605.64 kW, occurring at 18:45:00. The separate individual peak maxima are 67.95 kW (MT_125), 622.48 kW (MT_162), and 992.29 kW (MT_200), which sum to 1,682.72 kW. The simultaneous peak is 77.08 kW lower (a 4.58% diversity reduction).

### Evidence
- SRC_c895480d4a54 | timestamp '2012-01-16 18:45:00' | combined sum of MT_125, MT_162, MT_200 reaches peak
- SRC_c895480d4a54 | date 2012-01-16 | individual maxima: MT_125=67.95 kW, MT_162=622.48 kW

## 17a24aeb-88ff-4a13-9570-eb4316b7021e

Under the GRDF profile definitions, P011 designates low-consumption customers (annual consumption under 6 MWh, typically cooking/hot water only). A single-month use of 125 MWh in February contradicts P011 and suggests an industrial/heating profile like P017-P019.

### Evidence
- SRC_caab194617f5 | customer profiling rules | P011 applies only to CAR < 6 MWh
- SRC_caab194617f5 | profile categories | 125 MWh in a single month is inconsistent with P011

## 17c8a8c6-6ca6-4f70-8002-b406a74cba4f

No, counting IfcSpace entities does not tell us the number of apartments because each apartment comprises multiple individual rooms plus shared circulation and service spaces. The model contains 285 IfcSpace entities and 80 distinct nonblank flat-label values (excluding '-'). However, flat labels are design property assignments that may include non-residential units, so they do not constitute a certified apartment census.

### Evidence
- SRC_9d189c949620 | IfcSpace & AR_Ruum.722_Eluruumi_number | 285 total IfcSpace entities, 80 distinct nonblank

## 17ec9b34-128e-422e-a46b-d7b2ec6dad1e

Two buildings have a point-only shape and need an outline: AFNXDGS3A76N and RPJ52H7SWNR2.

### Evidence
- SRC_c49f7085fa41 | AFNXDGS3A76N, RPJ52H7SWNR2 | shape type is Point rather than Polygon/MultiPolygon

## 185c14fc-4d8b-452b-a630-dce2fe7729a7

For the 2024 gas sample in England and Wales, the mean is 11,191.4 kWh and the median is 10,012.3 kWh. The mean is 11.78% higher than the median.

### Evidence
- SRC_ca354360133e | Table_5b and Table_5c, row 2024 | Mean: 11,191.4 kWh, Median: 10,012.3 kWh
- SRC_ca354360133e | Table_5, row 2024 | Mean is 11.78% higher than median (diff = 1,179.13 kWh)

## 18983a50-4abf-437f-8869-6f52830e7391

No, the DCC tabular export contains neither X/Y coordinates nor latitude/longitude columns (only text address fields). Exactly 1,241 records have Street recorded as null (and blank).

### Evidence
- SRC_a9426f7d7b10 | Tabular schema & Street field | Coordinate columns absent; 1,241 records with Street null

## 18a9e136-04af-40c8-87e1-5508ab351834

An exact count cannot be obtained because the 100–199m band crosses 150m. The tightest possible range is a minimum of 17 users (<50m [13] + 50–99m [4]) and a maximum of 27 users (adding all 10 in the 100–199m band) out of 57 users.

### Evidence
- SRC_1613187ceffd | accra.html / accra.pdf, Table 3, page 8 | Proximity bands: <50m (13), 50-99m (4), 100-199m (10)
- SRC_1613187ceffd | Calculation | Min = 13 + 4 = 17 users; Max = 13 + 4 + 10 = 27 users

## 19015b3f-d8b7-462e-b7c8-c78a8ce91cdb

Casualty 1 is age 0, but its casualty_class is 2 (passenger), not a driver. The associated driver (vehicle 1, bus/coach) is age 60. The audit falsely conflated the passenger infant with the driver.

### Evidence
- SRC_65a39d9d2386 | casualty-2025.csv | Collision 2025010606376 cas 1: age=0, casualty_class=2
- SRC_a1c476447c98 | vehicle-2025.csv | Collision 2025010606376 veh 1: age_of_driver=60

## 190c08e7-49a7-4188-b2ea-c1056051e2eb

In the supplied space inventory, exactly 285 spaces are marked heated (720_Köetav_pind = True), and 0 spaces are explicitly unheated. No, this is not evidence of metered heating use; it is a boolean design specification indicating spaces intended to be heated, not operational meter readings.

### Evidence
- SRC_9d189c949620 | IfcSpace, AR_Ruum.720_Köetav_pind | 285 spaces marked True (heated), 0 marked False
- SRC_cac67f78bb13 | SourceGuide.txt | design space flags are not operational metering records

## 191501a2-bcbd-466c-809e-a67a8c352af8

There are exactly 727,810 point records labelled with classification code 21 in the point file. No, we cannot confidently rename that class 'trees' from this packet: code 21 is a non-standard vendor/user classification, and the analysis protocol explicitly mandates: 'Do not infer a semantic label for an unexplained classification code.'

### Evidence
- SRC_f0fbee606ae6 | survey.laz | Exactly 727,810 point records have classification==21
- SRC_4d4d5999b8ba | Analysis definitions | 'Do not infer a semantic label for an unexplained

## 1922f8cc-1712-4f2d-b74d-3e1d5ca54b8b

Both the N50 and N52 departures leave Terminal One at 08:30:00 and arrive at Nilai Sentral at 09:15:00. Either departure reaches Nilai Sentral earliest, arriving at 09:15:00.

### Evidence
- SRC_625739440a7f | stop_times.txt | Trip R1705007_T6 (N50) departs 08:30, arrives 09:15
- SRC_625739440a7f | stop_times.txt | Trip R1705016_T3 (N52) departs 08:30, arrives 09:15

## 19aaa756-f839-4c0a-b5e9-74e3f468d757

No, the count of OsmRoad records cannot be called the number of separate roads because OpenStreetMap partitions a single physical street into multiple way segments (at junctions, speed changes, and lane splits) and includes node features. For example, Hämeentie consists of 159 separate OsmRoad records (such as osm:way/23207533 and osm:way/24454027), and Mäkelänkatu comprises 100 separate records.

### Evidence
- SRC_022c9f4ad7d0 | nodes | Multiple records share street names like Hämeentie (159
- SRC_37c01579003b | Section 2 | Single linear street features are represented as multiple

## 19c14448-43f4-4a17-9571-c544b1cdb88b

No. The GeoJSON coordinates are in WGS84 geographic degrees (EPSG:4326), whereas the x and y attributes in the millions are projected Swiss National Grid coordinates in metres (EPSG:2056). They cannot be mixed directly in Euclidean distance calculations without projecting both to EPSG:2056.

### Evidence
- SRC_2af3e1e5670c | x, y & geometry | geometry in EPSG:4326 degrees, x and y in EPSG:2056 metres
- SRC_d4e2d2d292c6 | ReadingGuide.txt | transform coordinates to EPSG:2056 metres before planar

## 1ae0ebbd-e58a-4b76-8d0b-ca3981eea2c0

The circular crowns (diameters 22.0 m, radii 11.0 m, centre distance 8.92 m) intersect with an overlap area of 188.94 square metres.

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | Trees 0029b9f2 and 0029b9f6 crown diameters 22.0 m

## 1af4836b-738a-4c81-86c7-59930c609c8d

stops.txt has 2,868 rows: 778 stop/platform locations (location_type 0/blank), 226 stations (type 1), 746 entrances/exits (type 2), and 1,118 generic nodes (type 3). The total row count includes stations, entrances and nodes, not platforms alone.

### Evidence
- SRC_9d999a4195e2 | stops.txt | 778 platforms, 226 stations, 746 entrances, 1118 generic

## 1b5c617d-c179-4340-b0b6-fc2d616c3c39

The teaching CSV contains exactly 8 client series (MT_003, MT_057, MT_125, MT_162, MT_200, MT_279, MT_347, MT_370). The original UCI repository dataset describes 370 client series (MT_001 to MT_370).

### Evidence
- SRC_c895480d4a54 | header row | 8 client columns from MT_003 to MT_370 plus timestamp
- SRC_320634154ffe | data.num_instances | original dataset contains 370 client points

## 1b8082c9-8205-47c8-b0b7-ddc9151a6852

No, is_active does not mean occupied. In RNB, is_active indicates whether the database identifier itself is currently valid/active (vs deprecated/merged), while status denotes the physical lifecycle state (such as 'constructed').

### Evidence
- SRC_c49f7085fa41 | Records.json | is_active=True denotes register identifier validity

## 1c02e517-afb6-4790-8cd9-56792cd47f0e

No, closing later does not mean it is open longer. On a normal Saturday, the station is open for 735 minutes (12.25 hours, 06:35–18:50), whereas on a holiday Saturday, it is open for 675 minutes (11.25 hours, 10:40–21:55). The station is open for 60 minutes (1.00 hour) less on the holiday Saturday.

### Evidence
- SRC_fe5a1ab1b0b3 | Massiac - Blesle, Samedi | normal hours 06:35-18:50 (735 min) vs holiday hours

## 1c7bc3e3-d5a5-49dd-9a44-cca55bdcf537

Building CG81TDJ17AXG has the largest measurable footprint, with an area of 4,002.49 m² in EPSG:2154.

### Evidence
- SRC_19befa46a111 | CG81TDJ17AXG | Largest polygon footprint at 4,002.49 m2

## 1d1103b2-a67f-4a14-b22f-993a3dad5ea9

There are 12 register records within the 75 m radius of WD-10651 in EPSG:2056, including the anchor tree itself.

### Evidence
- SRC_6d18ee871a91 | baumnummer=WD-10651 | 12 register records within 75 m Euclidean radius in

## 1d545a2a-0164-4267-b383-c765415ae5b2

Yes, transfer_type=4 permits the rider to remain on board. Scheduled separation between incoming arrival and onward departure is 0 seconds.

### Evidence
- SRC_98d8b66003b6 | transfers.txt | transfer_type=4 permits in-seat transfer with 0s

## 1d6a4082-81b1-4681-a180-6c133921a3b3

In 2024, detached houses used an average of 15,295.8 kWh compared to 6,591.3 kWh for purpose-built flats, a difference of 8,704.6 kWh and a ratio of 2.32 to one.

### Evidence
- SRC_ca354360133e | Table_5b, row 2024 | Detached: 15,295.8 kWh, Purpose built flat: 6,591.3 kWh
- SRC_ca354360133e | Table_5b, row 2024 | Difference: 8,704.55 kWh, Ratio: 2.32

## 1d73f7b8-7e34-441a-9f9e-3045a48836d1

No. The final record represents the municipal financial year '2018/2019' (running July 2018 to June 2019 in South African municipal accounting), not a January-to-December calendar year 2019.

### Evidence
- SRC_2c00a653a45a | row 42 | period label is '2018/2019' (financial year)

## 1dc0217e-65ca-463e-8274-3f8a4417e15e

Exactly 14 equipment IDs were added and 2 equipment IDs disappeared, resulting in a net change of +12 (from 5,074 to 5,086 equipment items). The net increase of 12 does not represent the 14 new installations.

### Evidence
- SRC_ab3be2a176cc | NeTEx_20261102.xml | 5,086 equipment elements (14 added IDs)
- SRC_6afa987dea8c | NeTEx_20261018.xml | 5,074 equipment elements (2 disappeared IDs, net change

## 1dcc2703-7442-4618-9ae2-35d2a178236c

Joining by all eight features, exactly 768 feature tuples match. Exactly 1 Y1 cell differs by more than 1e−10 (worksheet cell I32 is 6.366 while the CSV has 6.37), and 0 Y2 cells differ.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1 | 768 matched feature tuples with data.csv
- SRC_a08b15340994 | data.csv | 1 Y1 cell discrepancy (I32=6.366 vs 6.37), 0 Y2

## 1e0748e7-b9ae-43cb-ae1d-a587a67e666d

No. The supplied TIFFs are single-band 8-bit classification rasters and do not include the separate per-pixel probability or quality bands.

### Evidence
- SRC_64eab3416b2b | band structure | Single-band uint8 raster lacks per-pixel confidence band

## 1e95c9f4-c419-4e37-8ad5-2169b2d6b674

No, we cannot report that the customer was operating with no electricity demand for those two years; the publisher metadata states that clients created after 2011 were backfilled with zeros prior to onboarding. MT_370 records its first positive consumption value on 2013-01-01 00:15:00 (8,086.49 kW).

### Evidence
- SRC_320634154ffe | additional_info.summary | 'Some clients were created after 2011. In these cases
- SRC_c895480d4a54 | timestamp '2013-01-01 00:15:00', MT_370 | first non-zero reading is 8,086.4865 kW

## 1ed6a738-af9b-45ed-a5cb-c6e21b222150

Exactly 4 active trips on 4 November 2026 prohibit bicycles (bikes_allowed=2). The full trip table count (134) should not be used because it includes inactive and non-operational schedules across other dates.

### Evidence
- SRC_26d049dc8687 | trips.txt | 4 active trips on 2026-11-04 have bikes_allowed=2
- SRC_acc30d17ad8d | ReadingGuide.txt | Trip bike flag 2 prohibits bikes

## 1f1d2109-a75a-4ebf-99fa-e502391cf8bd

Across all classes, 22.73% of jointly valid Cape Town cells (7,803,716 out of 34,324,760 cells) have a different class label in the newer map.

### Evidence
- SRC_64eab3416b2b | Joint valid cell comparison | 7,803,716 / 34,324,760 cells differ (22.73%)

## 1f2196ba-fa27-4423-a8ed-6f2d3859bd7b

The 71% figure refers specifically to Nairobi rather than Kenya as a whole. An accurate headline keeping place and period intact would be: 'In Nairobi, 71% of Road Traffic Fatalities Were Pedestrians (2011–2020)'.

### Evidence
- SRC_78771532494d | excerpt page 13 | 71% of road traffic crash deaths in Nairobi are

## 1f444700-349c-444f-8cc1-b5b3579dab55

Use the single published 2025 cumulative figure of 114,201 trees. Adding cumulative column entries double-counts earlier progress repeatedly; only the latest cumulative entry reflects the true net gain since 2020.

### Evidence
- SRC_6eef62cb8980 | records.csv | solde_net_cumule for 2025 is 114,201; cumulative entries

## 1f485499-dc32-4bff-af25-19fbe1592e36

No, we cannot use the two supplied GeoJSON files to locate the buildings on a map. While the 2022 GeoJSON contains 22 features and the 2025 file contains 42 features, exactly 0 of them contain usable coordinates: every feature in both files has a null geometry (geometry: null), providing only tabular properties without spatial geometry.

### Evidence
- SRC_001ef98f058f | certificates-2022.geojson | 22 features, all with geometry: null
- SRC_ed3535b00aaa | certificates-2025.geojson | 42 features, all with geometry: null

## 1f683eb8-febb-44a9-a268-f5b235e82075

The actual all-row mean Energy_Use_Intensity across the entire CSV is 215.53 kWh/m² (specifically 215.5262 kWh/m² across 812,636 rows). Equal weighting of the two weather-group means (Historical mean 217.91 kWh/m² across 408,670 rows, and 2030 mean 213.11 kWh/m² across 403,966 rows) gives 215.51 kWh/m² instead.

### Evidence
- SRC_e962e3fc4df4 | all 812,636 rows | mean Energy_Use_Intensity is 215.53 kWh/m²
- SRC_e962e3fc4df4 | Weather_File groups | Historical mean is 217.91 kWh/m² (n=408,670); 2030 mean

## 1f776d8e-f5a9-4305-9eac-40821f7c4ce3

For record Tree_code 607, the Act_height is 15 m, the Height class is 4, and the Age is 0. Age 0 represents a categorical stage code in the metadata rather than a literal zero-year age.

### Evidence
- SRC_3670aa7c7878 | Tree_code 607 | Act_height=15, Height=4, Age=0

## 201d819f-40ab-4733-a725-23279afe68d2

No, we cannot promise an end-to-end working step-free route to each quay. While the station WheelchairAccess flag is true in the static XML, both PMR platform lifts connecting to the quays (ASC.PMR 1013 ASA5 for Voies 52/54 and ASC.PMR 1014 ASA6 for Voies 51/53) are recorded as broken ('KO') in equipment-status.csv.

### Evidence
- SRC_5195dc68e716 | Magenta lifts | ASC.PMR 1013 ASA5 and 1014 ASA6 both recorded as 'KO'
- SRC_ab3be2a176cc | StopPlace Magenta | WheelchairAccess=true overridden by operational lift

## 20547dbd-ac17-4440-babf-6b5023697715

No, you should not tell your colleague that there is no Outremont file. Although the coverage table notes Outremont data as unavailable ('données non disponibles') in the central system, this data package specifically includes a separate borough extract file (outremont.csv).

### Evidence
- SRC_18ad7d6486a3 | outremont.csv | separate Outremont borough tree inventory file provided
- SRC_802b7f615d88 | row 13 (Outremont) | table states 'données non disponibles' under central GDV

## 20560b39-7aed-4bee-a217-b49e57ffb3a7

For Thames Valley, recorded serious casualties are 677 and the severity-adjusted serious total is 734.04 (difference of +57.04). The adjusted number should be described as an estimated expected total under injury-based reporting.

### Evidence
- SRC_65a39d9d2386 | casualty-2025.csv | Thames Valley: 677 recorded serious, 734.04 adjusted
- SRC_c7df263a4ff2 | severity-guidance.txt | Adjusted figures model probabilities as if all forces

## 20abdd42-06bf-4526-a214-a71727cffccd

Annual rentals grew from 1,243,103 in 2011 to 2,049,576 in 2012, representing an annual growth of 64.88% relative to the 2011 baseline.

### Evidence
- SRC_7824dbf4af25 | day.csv | 2011 total: 1,243,103; 2012 total: 2,049,576 (+64.88%

## 23183b3d-bb34-42df-a4d5-d09b9675f65f

No. Built-up raster cells measure 2D surface area (100 m² per pixel), which cannot be converted into linear road network distance or centerline length without a vector road layer.

### Evidence
- SRC_64eab3416b2b | Built-up class 50 | 2D areal pixels cannot yield 1D network length

## 235dcbfa-6b38-4c5e-9301-63433546329f

The leg from Station St lift vic:rail:BON_LI2 to platform 2 (stop 11229) disproves a walking-only route: it is an elevator (mode 5, pathway vic:rail:BON_LI2_11229_elevator_1) assigned 60 seconds traversal time.

### Evidence
- SRC_4777e72e4288 | pathways.txt | BON_LI2 to 11229 is mode 5 elevator with traversal_time 60

## 238b8e38-405e-4c37-85ba-0d6ad910cc3f

No, you cannot treat every distinct Essence_Latin label in Montréal-Nord as a biological species. While there are 155 distinct labels, they include administrative and management placeholders such as 'SANS REMPLACEMENT' (600 records, indicating a vacant planting pit that will not be replanted) and 'A CHOISIR' (195 records, indicating an undetermined species selection).

### Evidence
- SRC_ed743ed98277 | Essence_Latin column | 155 distinct text values
- SRC_ed743ed98277 | Essence_Latin counts | 'SANS REMPLACEMENT' appears 600 times and 'A CHOISIR'

## 23b0c7c2-3fd8-46a8-970e-af685f9921e2

No, severity adjustment decreases Hampshire's total: recorded serious is 949, adjusted serious is 905.89, giving a signed change of -43.11 casualties.

### Evidence
- SRC_65a39d9d2386 | casualty-2025.csv | Hampshire recorded serious 949, adjusted serious 905.89

## 23c0498d-d5fd-438d-a182-75910d3f0cc9

PVGIS 5.3 was released on 22 September 2024, and the latest data year included in that release is 2023.

### Evidence
- SRC_bcf6d961527d | Section 3.3, page 13 | PVGIS 5.3 released on 22 September 2024
- SRC_bcf6d961527d | Table 2, page 15 | Time frame extends up to 2023

## 241eb132-9788-4a3c-b0a4-0e608bed67b1

The European share decreased by 15.00 percentage points (from 69% to 54%), which represents a relative decline of 21.74% in Europe's traffic share.

### Evidence
- SRC_bcf6d961527d | Section 3.1, page 12 | European IP share fell from 69% to 54%
- SRC_bcf6d961527d | page 12 | Delta: -15.00 pp (-21.74% relative change)

## 24e7193a-c829-4015-bb02-c38a492ab016

For X1 = 0.74, X6 = 2 and X7 = 0.40, setting X8 = 3 gives the smallest Y2, with a response of 16.08.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 212-216 | smallest Y2 is 16.08 at X8=3

## 25902f49-b821-486a-979e-45bb375fe481

No, the dictionary does not support treating Coord_X and Coord_Y as longitude and latitude. Coord_X and Coord_Y are projected planar coordinates in metres under the Québec Modified Transverse Mercator (MTM Zone 8, NAD83) system; geographic WGS84 longitude and latitude are provided in separate columns named Longitude and Latitude.

### Evidence
- SRC_38ac8a9325e9 | page 2, Coord_X and Coord_Y | 'Projection : Québec Modified Transverse Mercator (NAD83)
- SRC_38ac8a9325e9 | page 3 | separate entries for 'Longitude : Position géographique

## 25f916dc-8087-4e0f-b415-f3402b9d4598

No. Weather category 4 does not mean zero rentals. There are 3 recorded hourly rows for category 4 with a mean of 74.33 rentals (counts 36, 164, and 23).

### Evidence
- SRC_9653e8986c3b | hour.csv | 3 rows have weathersit=4 (mean cnt 74.33: 36, 164, 23)

## 260fc976-4d30-495c-8875-3cf11eb8f533

Exactly 175.94 hectares (175.9368 ha, representing 189,376 grid cells of 10×10 US survey feet) have a maximum-return grid value but no class-2 grid value. A blank class-2 cell does not mean ground elevation is zero; it indicates that no bare-earth returns were intercepted within that cell (e.g. over water bodies, dense canopy, or building structures).

### Evidence
- SRC_ab27302fdbf5 | raster cell masks | 189,376 cells have valid eligible_max (175.94 ha at
- SRC_eef2ede17e57 | raster cell masks | class2_min ground elevation is NaN across these 189,376

## 26d00e48-fad6-4314-8386-2196ae87aafa

Yes, for CSV line 2, evaluating the formula ((Total_Heating_Energy / HVAC_Efficiency) × Heating_Primary_Conversion_Factor + Total_Electricity_Energy × Electricity_Primary_Conversion_Factor) / Total_Building_Area yields exactly 281.89 kWh/m² (281.8935 kWh/m²). This matches the reported Energy_Use_Intensity of 281.89 kWh/m² to two decimal places.

### Evidence
- SRC_e962e3fc4df4 | line 2 | Total_Heating_Energy=13009.29, HVAC_Efficiency=0.7
- SRC_e962e3fc4df4 | line 2 | reported Energy_Use_Intensity is 281.89 kWh/m²

## 283d15fb-fb85-4643-8cdf-1453355d1e27

In the consolidated snapshot (current.csv), there are 219,419 street trees (INV_TYPE = 'R') and 116,876 off-street trees (INV_TYPE = 'H'), giving an exact total of 336,295 records.

### Evidence
- SRC_0de361fa3c73 | INV_TYPE column | R (rue) has 219,419 rows; H (hors rue) has 116,876 rows
- SRC_38ac8a9325e9 | page 2, Dictionnaire des données | 'Invent : H pour Hors rue, R pour arbre de Rue'

## 285f7282-a4d8-498b-bc20-9cea80403f10

Reported average FBE claims increased by 6,837 from 16/17 (96,541) to 17/18 (103,378), which is a 7.08% increase relative to 16/17.

### Evidence
- SRC_023c01f251ef | rows 10 & 11 | 16/17: 96,541; 17/18: 103,378; increase: 6,837 (7.08%)

## 289a8f13-c14b-488c-a596-9304a5e0253e

Foxrock-Carrickmines has 2,483 records with a raw mean Act_height of 8.72 m, whereas Ballinteer-Marley has 823 records with a raw mean Act_height of 9.24 m. Foxrock-Carrickmines has more records (2,483 vs 823), while Ballinteer-Marley has the higher mean height (9.24 m vs 8.72 m).

### Evidence
- SRC_3670aa7c7878 | DLR.json | Foxrock-Carrickmines: 2,483 records, mean 8.72 m
- SRC_3670aa7c7878 | DLR.json | Ballinteer-Marley: 823 records, mean 9.24 m

## 289b4695-f1ec-41fd-85a7-6d55aa8fa619

There are 10 buildings with a BDNB reference but no BD Topo reference: 9P9Q7A1KN78Z, SBSZGGYHDNFJ, AFNXDGS3A76N, CZ5GSPZNRB2T, WNP8P15PAA4H, V4EHWNB6TMTE, 6EPSJNF96AH7, 5VZKNY7G7FFG, GF5NDPT3BSQ3, and RPJ52H7SWNR2.

### Evidence
- SRC_c49f7085fa41 | ext_ids | 10 buildings contain source bdnb without source bdtopo

## 29422909-83f4-4887-9623-716219cde8dc

In July 2026, raw consumption is 5,386 GWh and corrected consumption is 5,442 GWh. Subtracting raw from corrected gives 56 GWh, whereas the separately published correction column records 55 GWh, showing a 1 GWh mismatch.

### Evidence
- SRC_caab194617f5 | row mois_annee=2026-07-01 | Raw: 5,386 GWh, Corrected: 5,442 GWh (diff = 56 GWh)
- SRC_caab194617f5 | row mois_annee=2026-07-01 | Published correction: 55 GWh (1 GWh mismatch)

## 29606bcf-e0b7-438f-85e9-64ab9c184633

Roughly 5.17% of transport tweets were crash reports (45,000 of 870,000). That amounted to 1.50 reports per distinct crash (45,000 reports across 30,000 unique crashes). The three counts are: 870,000 transport tweets, 45,000 crash reports, and 30,000 crashes.

### Evidence
- SRC_78771532494d | Page 8-9 (printed 6-7) | 870,000 transport tweets, 45,000 crash reports, 30,000

## 29bf25fc-b81d-4fbc-83c2-fb6a89cc2823

No. Space heating flags and area dimensions alone cannot determine annual heating consumption in kWh or an energy-efficiency rating; that requires dynamic building energy simulation, weather/climate data, building envelope U-values, HVAC equipment efficiencies, and actual operational occupancy schedules.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc | geometric model and design flags lack operational thermal
- SRC_cac67f78bb13 | SourceGuide.txt | architectural design export is not an operational energy

## 29d0ff6c-c085-4545-a9e0-754b60b6c803

There are 54,562 paired valid pixels that give a negative DSM-minus-DTM value, representing 0.34% of the tile's 16,000,000 valid pixel pairs.

### Evidence
- SRC_f0fbee606ae6 | surface.tif and terrain.tif | 54,562 negative difference pixels out of 16,000,000
- SRC_f0fbee606ae6 | Analysis.md | Raw height differences retain negative values without

## 29d5566f-c795-4b6c-a2d5-2097b25ccbea

Both day.csv and hour.csv sum to exactly 3,292,679 total rentals, with exactly 0 dates where their daily cnt totals disagree.

### Evidence
- SRC_7824dbf4af25 | day.csv | Total cnt: 3,292,679 across 731 dates
- SRC_9653e8986c3b | hour.csv | Total cnt: 3,292,679; 0 date-level discrepancies

## 2a717a40-0b32-4bc8-a17c-58d405f5bc64

The argument omits temporal spillover effects: while crashes fell sharply during curfew hours, those reductions were fully offset by increased crash rates during pre-curfew hours as drivers rushed home at higher speeds.

### Evidence
- SRC_78771532494d | Page 27 (printed 25) | Spillover rush before curfew offsets reductions during

## 2a8b8787-8241-471b-8632-719c37740344

No, 27.52 m is the roof elevation above the national vertical datum (NN / N2000), not height above ground. Ground level is 3.39 m. The building's recorded height above ground is 24.13 m (measured_height: 24.13 m).

### Evidence
- SRC_022c9f4ad7d0 | properties_json | measured_height=24.13m, highestroof=27.52m

## 2b40448a-dccc-422d-bf6b-6f8a04e1318a

The slide figure of 308 reflects everyone in a collision involving a bus (vehicle_type 11). Exactly 286 pedestrians were linked to the bus vehicle record itself (difference of 22 pedestrians).

### Evidence
- SRC_65a39d9d2386 | casualty-2025.csv | 308 pedestrians in bus collisions vs 286 linked to bus
- SRC_a1c476447c98 | vehicle-2025.csv | Matching by collision_index and vehicle_reference gives

## 2bbd6309-d3ca-4458-b22d-11e2702ad6b4

After trimming whitespace, exactly 6,060 DLR records have nonblank Location text, covering 37.33% of the 16,235 records in the full export.

### Evidence
- SRC_3670aa7c7878 | DLR.json | 6,060 records have trimmed Location != '' out of 16,235
- SRC_36c9e32d5795 | Analysis conventions | Whitespace trimming applies to text field validity checks

## 2c2bb10d-2a8e-490a-b2f0-585e9705eb39

For MT_162 on 25 March 2012, the mean of all 96 reported values is 164.34 kW, whereas the mean after dropping every zero (88 values) is 179.28 kW. They do not measure the same thing: the 96-row mean averages across artificial zero-fill rows inserted during the clock shift, while the non-zero mean measures active load during operational intervals.

### Evidence
- SRC_c895480d4a54 | date 2012-03-25, MT_162 | mean of 96 rows is 164.34 kW; mean of 88 non-zero rows is
- SRC_320634154ffe | additional_info.summary | values in kW per 15 min with zero-fill conventions

## 2ce7e6d7-3a30-4861-9815-656821dacf41

parcel links were returned for S9A8TZSDNXME. Parcel 59350298AD0274 covers the largest share of the building geometry at 92.09%.

### Evidence
- SRC_73c107c36dd2 | S9A8TZSDNXME | 14 plots; parcel 59350298AD0274 bdg_cover_ratio is

## 2d0f79df-75d4-4f3c-9b11-d956696b675e

No. These files provide aggregate citywide hourly totals, not station-level coordinates, station names, or real-time dock availability.

### Evidence
- SRC_7824dbf4af25 | day.csv | System-level aggregate records without station

## 2d348a43-192f-4cd9-9e84-1c18222f6157

The North quay continuous geometric polygon area is 81,306.89 m², while the centre-selected raster support area is 81,307.12 m² (1,300,914 cells at 0.0625 m² per cell), giving an absolute difference of 0.23 m². This is not a projection mistake; rather, it is the expected discretization difference between a smooth continuous vector polygon boundary and discrete 0.25 m raster pixels.

### Evidence
- SRC_157f7bbe36d1 | StudyAreas.geojson | North quay study polygon EPSG:27700 area is 81306.89 m²
- SRC_4d4d5999b8ba | Analysis definitions | Centre-in rasterization at 0.25m gives 1,300,914 pixels =

## 2d756935-26c9-4eca-9350-06fd05f9c543

tree points lie within 20 metres of park tree 00008100_0014f10e (inclusive), comprising 7 neighbouring trees plus the centre tree itself.

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | 8 points within 20.0 m planar distance of

## 2e6b0310-f051-44c2-bfc8-6950df0cff75

There are 94 distinct native art_bot labels and 36 distinct gattung labels across the two layers. The art_bot count cannot simply represent biological species because it includes cultivars, hybrids, and taxon variants.

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | 94 distinct art_bot and 36 gattung labels
- SRC_19438b79f2d9 | SourceGuide.txt | Native botanical labels include cultivars and hybrids

## 2f0c8d1a-207d-4fe8-9e5d-9f2ac22471e2

The workbook supplies 10 records covering annual period labels from '08/09' through '17/18'. Its value column indicates 'Average FBE claims per year', representing an annual arithmetic average of monthly claim counts rather than a cumulative total.

### Evidence
- SRC_023c01f251ef | Sheet1 | 10 annual records ('08/09' to '17/18'), column 'Average

## 2f7e8409-c799-4e6c-9b61-1cf5204527aa

Horizontal coordinate system: State Plane Coordinate System 1983, Washington North zone (SPCS Zone 4601), NAD83 (2011 realization), with linear coordinates in US survey feet. Vertical reference: North American Vertical Datum of 1988 (NAVD88) using Geoid 18, with elevations in US survey feet.

### Evidence
- SRC_ba4d4f7707e8 | spcszone & horizdn | State Plane Zone 4601, NAD83 2011
- SRC_ba4d4f7707e8 | altdatum & altunits | NAVD88 Geoid 18, U.S. feet

## 2fa84d08-411b-43e4-b4ef-73184ab2d52e

The periods qualifying with reported loss strictly above 7% and at least 700,000 customer accounts are: '2014/2015', '2015/2016', '2016/2017', and '2017/2018' (4 periods).

### Evidence
- SRC_2c00a653a45a | rows 38-41 | 2014/2015 (7.70%, 724,477), 2015/2016 (10.71%, 734,005)

## 2fba2039-aa20-487b-96c1-971e34125389

No, this is not evidence of a unit error. The declared elevation of 1.korrus (0.) is a relative storey level within the building, while model-world Z=14.30 m comes from the project placement origin (#83 Z=14,300 mm = 14.30 m). Both consistently use millimetres.

### Evidence
- SRC_9d189c949620 | #83 & #7340 | Relative storey level 0 vs site datum elevation 14,300 mm

## 300bf545-6758-49eb-a8b1-d8d97a2552ca

Applying the first record's hot-water rate of 0.5 L/(m²·day) to 160.5 m² over 365 days yields 29,291.25 litres of water. With density 1 kg/L, heat capacity 4.186 kJ/(kg·K), and 35 K rise, useful thermal energy is 4,291,460.55 kJ = 1,192.07 kWh. At 0.8 boiler efficiency, annual input energy is 1,490.09 kWh.

### Evidence
- SRC_e962e3fc4df4 | line 2, Domestic_Hot_Water_Usage | value is 0.5 liter/m²/day
- SRC_89ab1f7a4441 | ReadMe sheet, row 13 | Domestic_Hot_Water_Usage unit is liter/m²/day

## 30262197-7679-4899-8ed2-2d3dc3ec6fd0

That timestamp dates the creation of the external reference link between the RNB record and the BD Topo identifier in the database (2024-02-08), not the building's physical construction date.

### Evidence
- SRC_c49f7085fa41 | CG81TDJ17AXG | ext_ids link created_at timestamp records registration

## 302f2280-31c8-4193-8679-c544e862c4e1

Exactly 61 DCC rows are labelled Suitable Planting Location; 2 have Condition marked Fair (58 NaN, 1 Stump). No, this does not make them confirmed trees; they represent vacant sites identified for future planting.

### Evidence
- SRC_a9426f7d7b10 | Species, Condition fields | 61 Suitable Planting Location rows, 2 marked Fair; vacant

## 305d78ae-c44e-4100-9629-82f6e03fa1e8

The stored maximum Act_height is 89.0, attained by two records: Tree_code 194608 and 205204. No, we would not be justified in silently changing it to 8.9; per analysis conventions, recorded data must be preserved without undocumented alterations.

### Evidence
- SRC_3670aa7c7878 | Tree_code 194608, 205204 | Act_height=89.0
- SRC_36c9e32d5795 | Section 4 | Preserve recorded values without inventing undocumented

## 30a08018-04e6-4e57-9d9f-077ae330da2c

No. Multiplying maximum kVA by 8,760 hours and the average monthly load factor yields only an approximation, not exact annual kWh, because monthly load factors and power factors vary across the year and maximum kVA is an instantaneous apparent power peak (kVA) rather than active real power (kW).

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx | peak kVA and average load factors are non-linear
- SRC_ef090e9a42da | SourceGuide.txt | preserve distinct power (kVA/kW) and energy (kWh) units

## 30da4003-e8d1-4a2e-80b1-f8321ca8d61e

Three other supplied building markers fall within 400 metres: 1ZCBVGT8J9B2 (244.70 m), 9P9Q7A1KN78Z (321.98 m), and F4MYKX9KMHRT (360.38 m).

### Evidence
- SRC_c49f7085fa41 | point | Straight-line EPSG:2154 distances from CG81TDJ17AXG marker

## 30fe1345-21de-4df6-aa0b-1e739ec1e7db

There are 0 blank hourly cells, but not every date has 24 hours: exactly 165 absent date-hour pairs exist across 76 affected dates (17,379 actual vs 17,544 expected).

### Evidence
- SRC_9653e8986c3b | hour.csv | 0 null cells; 17,379 rows leave 165 missing date-hour

## 3127a6d0-73b5-4748-a1fe-54fabd44bba2

The matched 2024 gas sample represents roughly 211.99 TWh of gas consumption, calculated from 18,942,019 dwellings with a mean use of 11,191.4 kWh.

### Evidence
- SRC_ca354360133e | Table_5a and Table_5b, row 2024 | 18,942,019 dwellings * 11,191.39 kWh = 211.99 TWh

## 332b362d-7b4c-4fdc-aa49-3c4874d1e331

The mismatching headers are 'Heating_Usage' in the ReadMe workbook (row 23) and 'Heating_Energy' in the CSV table (column 26). The lookup fails because the publisher renamed the field to Heating_Energy in the exported CSV.

### Evidence
- SRC_89ab1f7a4441 | ReadMe sheet, row 23, col 1 | parameter listed as 'Heating_Usage'
- SRC_e962e3fc4df4 | line 1 header | column header is named 'Heating_Energy'

## 3347be93-12d5-44fa-9a3c-e5ed45d80f83

There are 10,234 keys that occur only in the register and 6,321 keys that occur only in the inventory BK_ group (with 70,908 keys in common). No, you cannot label them as planted and felled trees; the differences stem from different dataset vintages, source scopes, and derivation methodologies rather than audited felling and planting records.

### Evidence
- SRC_6d18ee871a91 | baumnummer | 10,234 keys only in register
- SRC_2af3e1e5670c | baumnummer | 6,321 keys only in inventory BK_ group

## 34e9567c-d99a-4cda-9b6e-e248ff1ac401

Period '15/16' has the largest reported average FBE claims figure, with a value of 125,304.

### Evidence
- SRC_023c01f251ef | row 9 | period '15/16' maximum value 125,304

## 350ff8f9-fcf5-442f-aed9-6e1bc555ec80

No, that is not a fair reading of the report. The reported Mean Absolute Bias Error (MABE) of less than 1% applies specifically to laboratory calibration benchmarks of modern crystalline silicon (cSi) modules from the European Solar Test Installation (ESTI) 'in almost all cases', not to every individual roof assessment, real-world installation, or thin-film technology. Furthermore, the updated coefficients had not been rolled into the online model at the time of the report: the calibration paper was under review, and the online PVGIS service will only be updated once the study is formally published.

### Evidence
- SRC_bcf6d961527d | Page 18, Section 4.2 | MABE under 1% achieved for modern cSi power matrix
- SRC_bcf6d961527d | Page 18, Section 4.2 | 'Once published, the online PV performance model in PVGIS

## 3534cde7-793b-4c07-acdb-959b4c42ee0f

Adding an upper HVAC bound of 4 would exclude exactly 11,081 shortlisted rows, leaving 9,261 rows remaining in the shortlist. It is not a harmless formatting change; it eliminates more than half (54.47%) of all candidates that meet the other efficiency criteria.

### Evidence
- SRC_e962e3fc4df4 | shortlist filter (n=20,342) | 11,081 rows have HVAC_Efficiency > 4.0; 9,261 rows have
- SRC_89ab1f7a4441 | ReadMe sheet, row 12 | range stated as 0.45 to 4

## 35422437-71cd-43c8-a266-e8395c04828e

For 30 October 2012, there are 11 recorded hourly rows, starting at hour label 13 and ending at hour label 23.

### Evidence
- SRC_9653e8986c3b | hour.csv | 2012-10-30 has 11 rows spanning hour 13 to 23

## 35914c48-64ca-42e0-bf62-33ba1f71c6eb

No, that is not a valid match. In the crown drawing, objectid 1 corresponds to tree SE-5521 (objid 100001), whereas in the register, objectid 1 corresponds to tree nn-1851 (a walnut tree outside the city area). You should inspect and join on baumnummer (or objid) instead.

### Evidence
- SRC_abecc73b3d4f | objectid=1 | tree SE-5521
- SRC_6d18ee871a91 | objectid=1 | tree nn-1851

## 35bf771d-aa1c-4454-8370-ca4f34dd067e

No, Operator A alone is not enough. Operator B contributes 11 additional route IDs: N10A, N10B, N11, N30A, N30B, N31, N32, N34, N53, N70, and N71.

### Evidence
- SRC_625739440a7f | routes.txt | 11 route IDs in operator A
- SRC_e4d02c4824ef | routes.txt | 11 additional route IDs unique to operator B

## 36603af3-1907-40d1-8824-3a2326f19b1a

Using the detailed results, the national mean travel time is 270.4 minutes for walking only and 87.4 minutes for the pragmatic scenario. The pragmatic scenario is 183.0 minutes shorter than walking only (270.4 - 87.4 = 183.0 minutes), which represents a 67.68% reduction in mean travel time ((183.0 / 270.4) * 100 = 67.68%).

### Evidence
- SRC_4a8d9f329087 | Results, p. 12 | Walking-only mean travel time 270.4 min vs pragmatic 87.4

## 371cf691-d5eb-4a90-b8fa-07efe34c4f3a

Among casualties linked to Metropolitan Police bus/coach vehicle records (vehicle_type 11), 829 were passengers (casualty_class=2), representing 70.92% of the 1,169 linked casualties (or 845 of 1,205 = 70.12% if including minibuses).

### Evidence
- SRC_65a39d9d2386 | casualty-2025.csv | 829 passengers among 1169 casualties linked to bus/coach

## 377d1f5b-8dfb-4628-b237-c2182daa6d8e

Yes. In line with Météo-France decadal updates, the 30-year reference period was updated to 1991–2020. This shift must be noted in longitudinal comparisons because a warmer baseline alters calculated degree-days and climate-correction ratios.

### Evidence
- SRC_caab194617f5 | reference climatology | Update to 1991-2020 normal climate baseline
- SRC_caab194617f5 | technical methodology | Reference climate decadal adjustment

## 380d7c9a-6313-4924-9a31-3accae777a09

The marker coordinates are longitude 3.106101 and latitude 50.628715 in WGS84. For the building outline, use the 'shape' field from the record (or 'geometry' in the GeoJSON).

### Evidence
- SRC_c49f7085fa41 | S9A8TZSDNXME | point coordinates [3.106101, 50.628715] and outline field

## 380ee610-ae9b-49f3-85ad-a47ccfc21860

No. Footnote 2 explains that 'unique visitors' counts distinct daily IP addresses including automated web spiders, so it does not equate to 7.4 million individual human users.

### Evidence
- SRC_bcf6d961527d | Section 3.1, page 11, Footnote 2 | Unique visitors counts daily IP addresses including
- SRC_bcf6d961527d | page 11 | IP addresses do not represent unique individual persons

## 38845aa6-21e5-40ac-848b-7713c8fe646f

The publisher metadata attaches Datenlizenz Deutschland - Zero - Version 2.0 (dl-de/zero-2-0), https://www.govdata.de/dl-de/zero-2-0.

### Evidence
- SRC_154de5e9512c | publisher_csw.xml | dl-de/zero-2-0 declared in CSW metadata
- SRC_19438b79f2d9 | SourceGuide.txt | Publisher data licence: Datenlizenz Deutschland-Zero-2.0

## 39bbd4e0-719c-4cfe-abf0-b5cc4d6d3136

No, that claims too much. The 68.91% figure applies only to critical requirements for pedestrian access to the bus stop (CA), whereas compliance with shelters, signage, and information displays is substantially lower (e.g. 0% of stops had Braille information).

### Evidence
- SRC_c0d5c6198792 | burgos.html / burgos.pdf, Section 3.1 | 68.91% compliance strictly measures pedestrian access to
- SRC_c0d5c6198792 | burgos.html / burgos.pdf, Section 3.3 | Overall full accessibility is much lower (0% Braille, 0%

## 39ebdbbd-e33d-408e-ae18-aa72548e47e5

The figures are 0.30 percentage points apart. This is not necessarily a contradiction, as 46% represents standard rounding to the nearest whole percentage point of 45.7%.

### Evidence
- SRC_78771532494d | excerpt pages 9-10 | Fatality share of eight high-risk counties (45.7% rounded

## 3bca02ef-98cd-49e4-bc6a-96234942dc84

Collision 199850A310813 occurred in event year 1998 and had an effective revision date of 28/09/2022. Three fields changed: local_authority_district changed from 594 to 599, location_easting_osgr changed from 190800 to 90800, and local_authority_ons_district changed from E07000023 to E06000053. These represent retroactive corrections to a 1998 event rather than a new 2022 collision.

### Evidence
- SRC_19af4c6b9290 | accident_index 199850A310813 | accident_year is 1998, effective_date_of_change is
- SRC_19af4c6b9290 | Rows 1-3 | Replaced local_authority_district (594->599), easting

## 3bd94b72-0c92-4770-b2c9-0854e6c1a928

The budget is 280.30 credits: 89 casual rentals (44.50 credits), 1,029 registered rentals (205.80 credits), plus 30 credits for the 2 active dates with rentals (2 × 15).

### Evidence
- SRC_7824dbf4af25 | day.csv | 2012-10-29 and 2012-10-30 total 89 casual, 1,029

## 3c58d4ae-a490-459d-8e0e-928d990ef5f1

No, the pair North quay study and Eastern blocks study does not fit our audit budget. Their combined cost is 23,997.01 units (11,504.55 units for North quay plus 12,492.46 units for Eastern blocks), which exceeds the 23,000.00-unit budget by exactly 997.01 units.

### Evidence
- SRC_f717c60ec3d8 | AuditCosts.csv | North quay (11504.55) + Eastern blocks (12492.46) =
- SRC_4d4d5999b8ba | Analysis definitions | Comparing against 23000 unit budget shows 997.01 units

## 3ce08d55-47de-48fe-824f-1262dc817b52

No, you cannot publish 100.91 as 100.91 tonnes of annual emissions or multiply it by floor area to get tonnes. The 'kgCO2 indicator' is an operational carbon intensity benchmark (in kg CO₂/m²/yr or a dimensionless DEC performance index comparing actual emissions to a reference benchmark building), not absolute tonnes. Furthermore, calculating total emissions requires the actual separate heating and electricity consumption figures and fuel-specific emissions factors.

### Evidence
- SRC_cbb06cd08102 | Row 1 (Civic Offices) | kgCO2 indicator is 100.91 and Total m² is 40862
- SRC_965feae5515b | Calculation conventions | Indicator is an intensity metric, not absolute tonnes

## 3d73a427-58f6-42ec-acb0-19b0b1f455fe

For the pragmatic scenario, 87.36% of the population (41.5 million people) live within one hour of an urban centre, while 12.3% (5.8 million people) live outside the two-hour threshold. These are not complementary groups, as they do not sum to 100% and exclude individuals residing in the intermediate one-to-two hour travel band.

### Evidence
- SRC_4a8d9f329087 | Table 3 & Results, pp. 1, 15, 16 | Pragmatic scenario has 87.36% (41.5M) within 1-hr and

## 3e02362a-1e94-48ae-84a4-c308c3f7a6c2

The recorded BD Topo external ID is BATIMENT0000000289807053, and the source version is bdtopo_2023_09.

### Evidence
- SRC_c49f7085fa41 | CG81TDJ17AXG | ext_ids lists id 'BATIMENT0000000289807053' with

## 3f57d36f-903d-4830-905e-d2e8a38bfb7d

According to the workbook ReadMe sheet, Occupancy_Level is given the unit 'Person', representing an integer headcount of occupants rather than an occupancy density in people per square metre.

### Evidence
- SRC_89ab1f7a4441 | ReadMe sheet, row 16, col 4 | unit is 'Person'
- SRC_89ab1f7a4441 | ReadMe sheet, row 16, col 5 | 'Occupancy_Level: The number of people regularly

## 3f802599-d758-4899-8a21-c2b185a11a3c

Do not label it inaccessible. Under GTFS rules, a child record with missing wheelchair_boarding inherits from its parent station vic:rail:BBN (Blackburn Railway Station), where wheelchair_boarding is 1 (accessible).

### Evidence
- SRC_9d999a4195e2 | stops.txt | Parent station vic:rail:BBN has wheelchair_boarding=1
- SRC_acc30d17ad8d | ReadingGuide.txt | A child boarding flag 0/blank inherits its parent

## 3f951fa1-cc97-46b1-8f3f-21b4eaeaec31

All 1,233 records across both layers carry the exact owner label 'Land Berlin'.

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | All 838 park records eigentuemer Land Berlin
- SRC_9ca54b6f58c8 | strassenbaeume.gpkg | All 395 street records eigentuemer Land Berlin

## 3f9efa94-f7dc-4535-a916-a471b9e420dd

No. The sum of all 768 Y1 values (17,131.93) represents simulation runs across theoretical building design permutations, not a physical building stock census or actual municipal energy consumption.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, column I | sum of 768 Y1 values is 17,131.93
- SRC_ef090e9a42da | SourceGuide.txt | data are simulation alternatives not bills or an

## 3fb0bfdb-6b77-47a2-a447-648f0f81a17e

The database contains 2,980 Building records and 2,980 distinct original CityGML IDs under normalisation (stripping dataset-specific export suffixes).

### Evidence
- SRC_022c9f4ad7d0 | nodes table | 2,980 nodes with label Building
- SRC_022c9f4ad7d0 | coverage.attributes | All 2980 Building nodes declared

## 41f0526b-765c-4914-8059-b8c09d1561f6

Alexanderstraße has the most records with 78 street trees. This is a local bounding-box extract total, not a whole-street Berlin inventory count.

### Evidence
- SRC_9ca54b6f58c8 | strassenbaeume.gpkg | Alexanderstrasse has 78 street-tree records in bounding

## 41fbafa1-cff8-4e85-bb09-d7b747d76e45

Figure 2 labels Nairobi, Kiambu, Nakuru, Machakos, Murang'a, Kericho, Makueni, and Kilifi. The colour scale measures road traffic fatalities from 2021 to 2023, where the red end signifies the highest fatality concentration.

### Evidence
- SRC_78771532494d | excerpt page 12, Figure 2 | Top eight high-risk counties and fatality heat scale

## 4278567c-fe61-4757-a2f1-b3c29654fb35

There are 100 building records in the extract, and 0 RNB IDs repeat (all 100 RNB IDs are completely unique).

### Evidence
- SRC_c49f7085fa41 | Records.json | Exactly 100 records and 100 distinct rnb_id entries

## 4283d79d-c385-4c7d-8837-e5e72a14db36

No, they are not an hour apart: 13:02:07.609+01:00 is identical to 12:02:07.609 UTC. Their actual separation is 0.046 seconds (12:02:07.655Z minus 12:02:07.609Z).

### Evidence
- SRC_05a9394d05c7 | anlagenbaeume.gpkg | GML timestamp 13:02:07.609+01:00
- SRC_532eef0afda1 | anlagenbaeume.geojson | GeoJSON timestamp 12:02:07.655Z

## 42b16149-2be3-4d9f-99aa-bd3d340c10b4

Decode using Latin-1 (ISO-8859-1 or CP1252) encoding to preserve French accents, and parse numbers using French comma-decimal formatting, interpreting 11,00 as 11.00 cm.

### Evidence
- SRC_18ad7d6486a3 | outremont.csv | Latin-1 encoding with comma decimal convention; 11,00

## 42ba3d19-558b-47b3-a615-4b305f8b8a34

Streets are not paved (unpaved/dirt), while sidewalks are board sidewalks (wood). The source note states 'Streets not paved. Board Sidewalks.'

### Evidence
- SRC_78ae4e9d8616 | Sheet 1 | General notes state 'Streets not paved. Board Sidewalks.'

## 43979b89-70e6-433d-bca3-201f6a7144c9

On 16 January 2012, MT_162 reaches its highest reported load of 622.48 kW (622.4814 kW) at the time label 2012-01-16 09:30:00.

### Evidence
- SRC_c895480d4a54 | timestamp '2012-01-16 09:30:00', MT_162 | peak load is 622.4814 kW
- SRC_320634154ffe | variable_info | values are float consumption in kW

## 43f6db7e-701c-4a06-9b90-34becebb1cdd

German genus labels (gattung_deutsch) are null, whereas 0 Latin genus fields (gattung) are null across all 1,233 records.

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | 18 null gattung_deutsch, 0 null gattung
- SRC_9ca54b6f58c8 | strassenbaeume.gpkg | 0 null gattung across street records

## 4400acff-f3e4-4a81-a863-b2043ede2c2d

Cape Town's tree cover share is 13.08% (320.0 km²), whereas eThekwini's northern extract has 46.46% (949.8 km²). No, this does not prove Durban is greener; ~20% of eThekwini is unmapped, and tree cover excludes shrubland and grassland.

### Evidence
- SRC_1c7414e9a264 | Tree cover shares | Cape Town: 13.08%, eThekwini extract: 46.46%; missing tile

## 4440035f-dba6-4aa4-a40a-64da859133b5

No, the simple average (37.78%) is incorrect because layer sizes differ. The true pooled share is 35.52% (438 / 1,233), weighted by record counts: 838 park records (31.50%) and 395 street records (44.05%).

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | 838 park records with 264 Tilia
- SRC_9ca54b6f58c8 | strassenbaeume.gpkg | 395 street records with 174 Tilia

## 444c12be-3af3-4af7-8323-0e6269ce91ff

Bushy Park contains the most Poor-and-tall screening records with 33 qualifying trees. No, the street with the largest overall inventory (Griffith Avenue, 1,005 trees) does not win; it has 25 qualifying trees.

### Evidence
- SRC_a9426f7d7b10 | DCC.json | Bushy Park has 33 Poor-and-tall trees; Griffith Avenue

## 44e888ea-b127-45f0-809c-af4a7f9ef4e1

From 2023 to 2024, requests fell by 18.10% (from 1,000 million to 819 million) while unique visitors rose by 23.33% (from 6.0 million to 7.4 million), moving in opposite directions.

### Evidence
- SRC_bcf6d961527d | Section 3.1, page 11 | Requests: 1B to 819M (-18.10%)
- SRC_bcf6d961527d | Section 3.1, page 11 | Visitors: 6.0M to 7.4M (+23.33%)

## 4561842e-c691-4087-ac83-b548f8da3c28

The inventory contains 77,229 IDs in the BK_ namespace and 72,900 IDs in the TLM3D_ namespace. No, they are not interchangeable labels; BK_ indicates trees sourced from the municipal tree register (Baumkataster), while TLM3D_ indicates trees automatically derived from swisstopo's topographic landscape model.

### Evidence
- SRC_2af3e1e5670c | baumnummer | 77,229 BK_ records and 72,900 TLM3D_ records
- SRC_9695810b87c3 | inventory-metadata.json | BK_ denotes Baumkataster and TLM3D_ denotes swisstopo

## 458438b2-6ab8-4519-aee1-fe4db5ecdb88

For Montréal-Nord (north.csv), there are 11,158 total rows, but only 11,009 distinct combinations of Arrond, Invent, and No_empl. Yes, using the simple row count would silently overcount those recorded tree keys by 149 duplicate records.

### Evidence
- SRC_ed743ed98277 | total rows | 11,158 data rows
- SRC_ed743ed98277 | distinct ['Arrond', 'Invent', 'No_empl'] | exactly 11,009 unique keys (149 duplicates)

## 459ba5de-4725-4d39-81fc-162853319778

The 20,666 records in the OsmRoad inventory break down into 5,277 nodes, 15,298 ways, and 91 relations.

### Evidence
- SRC_022c9f4ad7d0 | nodes | SELECT osm_type, COUNT(*) FROM nodes WHERE labels_json
- SRC_37c01579003b | Section 2 | OsmRoad incorporates OSM nodes, ways and relation

## 45ef6630-1e6f-44e5-ac09-e047fff788e0

Baseline annual use is 2,014.62 MWh. A 12% reduction saves 241.75 MWh, yielding annual savings of £16,922.78 at £0.07 per kWh.

### Evidence
- SRC_ca354360133e | Table_5b, row 2024 | 80 detached (15,295.8 kWh) + 120 flats (6,591.3 kWh) =
- SRC_ca354360133e | Calculation | 12% reduction = 241.75 MWh saved, at £0.07/kWh =

## 470ed480-8c9e-4639-94dc-bcf5892ee7f8

Only Wajir qualifies. Its scenario-7 one-hour access range is 21.47%–27.23% (upper end 27.23% < 30%), whereas Garissa's upper end is 37.52% and Mandera's is 45.67%.

### Evidence
- SRC_f1eb6591088a | kenya.html / kenya.pdf, Table 3, page 14 | Wajir Scenario 7: 24.21% [21.47%-27.23%]
- SRC_f1eb6591088a | kenya.html / kenya.pdf, Table 3, page 14 | Garissa upper: 37.52%, Mandera upper: 45.67%

## 475a06f0-ccc0-47be-9ef4-7febad339fdb

On working days, hour 17 has the highest mean cnt at 525.29 rentals. On other days, hour 13 has the highest mean cnt at 372.73 rentals.

### Evidence
- SRC_9653e8986c3b | hour.csv | Working day peak: hr 17 (mean 525.29); non-working day

## 47cc824c-55f1-4fae-b4a0-214a1035315b

The average footprint among buildings with a polygon is 174.34 m², calculated across a denominator of 98 buildings (total footprint 17,085.10 m² divided by 98).

### Evidence
- SRC_19befa46a111 | Buildings.geojson | Total area 17,085.10 m2 divided by 98 polygon records =

## 48fc0042-3f5d-4c6b-9990-6f74fc9ad0b2

Exactly 2,476 CityGML Building records (83.09% of the 2,980 Building records) have at least one OSM enrichment link (via ENRICHED_BY relationships).

### Evidence
- SRC_022c9f4ad7d0 | edges table | 2,476 distinct start_node_ids for relationship_type
- SRC_022c9f4ad7d0 | Calculation | 2,476 / 2,980 = 83.09%

## 4955ecfb-703f-4b66-bc8c-d620413d0c46

stops received the full checklist. 26 stops lacked any form of identification (shelters, signage, or displays) and were not entirely excluded; instead, line post and shelter were marked as 'No'.

### Evidence
- SRC_c0d5c6198792 | burgos.html | 405 stops reviewed for all requirements; 26 lacked

## 4997f6a7-22f1-4bc1-9977-1587701bafb0

In Montréal-Nord (north.csv), exactly 2,320 DHP values are blank (missing/NaN), and exactly 150 present values are zero or negative (≤ 0).

### Evidence
- SRC_ed743ed98277 | DHP column | 2,320 NaN entries; 150 numeric entries with DHP <= 0
- SRC_ed743ed98277 | non-missing DHP | 8,838 populated entries

## 4a234914-4be4-4e6b-b32d-800b117c82e1

The API row accounts for 33 of the 194 assistance emails in 2024 (17.01%). This cannot be taken as the overall user share needing API help because only a tiny fraction of users email support and most queries were unclassified.

### Evidence
- SRC_bcf6d961527d | Table 1, page 13 | API row: 33 out of 194 emails (17.01%)
- SRC_bcf6d961527d | Section 3.2, page 13 | Self-selected subset; only fraction sorted by subject

## 4aae90b2-3a8c-46ef-aea4-fdb4f98f2e16

No. The register (Baumkataster) only covers municipal trees in public street spaces and managed green spaces maintained by Grün Stadt Zürich, plus selected orchards and park trees; it explicitly excludes private gardens and woodland (forest).

### Evidence
- SRC_a906ac21f742 | notes | cadastre limited to GSZ-managed public street and park
- SRC_d4e2d2d292c6 | ReadingGuide.txt | register covers municipal management scope rather than

## 4b3ce667-6def-49fa-af78-1792f43e0ad4

Street tree 00008100_00150580 is outside the box. It crosses the northern boundary (northing 5820500.385) by 0.38 metres (0.39 m rounded).

### Evidence
- SRC_9ca54b6f58c8 | strassenbaeume.gpkg | Tree 00008100_00150580 northing 5820500.385 exceeds
- SRC_19438b79f2d9 | SourceGuide.txt | Query window 391000-392000 E, 5819500-5820500 N

## 4b82882b-0564-45c9-9053-d72d7a0fd24c

Requiring the category 'Residential and Recreation', the sum is 36.10 m² across spaces 1-1, 1-2, and 1-3. The unfiltered flat-label selection would also include space 105 (78.40 m², category Communication & Access), which is a common circulation area rather than a residential room.

### Evidence
- SRC_9d189c949620 | IfcSpace flat label 1 | Residential sum is 36.10 m² (spaces 1-1, 1-2, 1-3); space

## 4bae11fa-4bef-4534-a5a5-710394f85ef1

Keeping X1 = 0.74, X6 = 2 and X8 = 1, Y1 is 10.36 at X7 = 0.10 and rises to 14.52 at X7 = 0.40. This represents an increase of 4.16, or a 40.15% percentage increase relative to the X7 = 0.10 configuration.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 196 & 212 | Y1(X7=0.10)=10.36, Y1(X7=0.40)=14.52, delta=+4.16

## 4bbadf49-1d40-4132-b402-b7fabe7e0a80

There are 172 Metropolitan Police collisions dated Sunday between 00:00 inclusive and 02:00 exclusive. They should not be moved into Saturday: STATS19 records collisions strictly by civil calendar date.

### Evidence
- SRC_e2c1af58e0f2 | collision-2025.csv | 172 Met collisions with day_of_week=1 and time between
- SRC_6ff2cf7300da | Analysis.md | Sunday-midnight questions use calendar date, not renamed

## 4c061b01-0e8a-4db6-a47e-5a9b650af020

No. The authors did not treat the absence of a shelter as breaking mandatory access requirements; in their evaluation, bus shelter presence was treated as a non-critical / complementary element (evaluated for dimensional and signage compliance only where installed).

### Evidence
- SRC_c0d5c6198792 | burgos.html / burgos.pdf | Bus shelter classified as non-critical requirement (NCS)
- SRC_c0d5c6198792 | burgos.html / burgos.pdf, Section 3.2 | Shelter presence evaluated conditionally where present

## 4c7b0f6d-6d9e-4cb5-8efd-804d0d50128e

A defensible label is '2021 Satellite-Derived Tree Cover (10m ESA WorldCover)', distinguishing it from a ground-truth municipal tree inventory.

### Evidence
- SRC_64eab3416b2b | Attribution.txt | ESA WorldCover 2021 10m satellite classification

## 4d72e11f-a726-4ad0-9216-df66b1215c51

About 32.47% (25 of 77 minibuses) had telematics, leaving 52 minibuses with feedback collection only. Passenger comments were collected because they provide qualitative risk insights (e.g. driver fatigue, alcohol) and service preferences beyond telematics metrics.

### Evidence
- SRC_78771532494d | Page 26 (printed 24) | 25 of 77 minibuses had telematics (52 without)

## 4d96b5e9-bd18-4732-b3f0-3df0f60a1324

The orientation codes that occur in X6 are 2, 3, 4, and 5. No, the supplied catalogue metadata does not tell us which code means north, as orientations are recorded as integer codes without an explicit compass legend.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, column F (X6) | orientation codes 2, 3, 4, 5
- SRC_584fe4da9221 | variables X6 | Orientation defined as integer without compass legend

## 4dbd5921-8a62-4012-ba55-4cf64d8acba2

No, MT_003 and MT_162 do not agree with the publisher's blanket statement that all points are zero during the spring missing hour. At timestamp 2012-03-25 01:15:00, MT_162 is recorded as 0.0 kW, but MT_003 records an active non-zero load of 1.74 kW (1.7376 kW), directly contradicting the blanket claim.

### Evidence
- SRC_c895480d4a54 | row 43108, timestamp '2012-03-25 01:15:00' | MT_003 records 1.7376 kW while MT_162 is 0.0 kW
- SRC_320634154ffe | additional_info.summary | publisher claims March missing hour values are zero for

## 4dfaccaa-548c-48cd-8d45-a100c159515b

No. Value 50 is the discrete categorical classification code for 'Built-up' land cover under the ESA WorldCover legend, not a 50% probability.

### Evidence
- SRC_64eab3416b2b | legend metadata | Value 50 represents categorical Built-up class

## 4e41abc3-3226-41de-b439-fac8b9f02480

There are exactly 341 DLR records listed under Weston Park (Site_name == 'Weston Park'), with a mean recorded Act_height of 7.54 m (7.5381 m) across every matching record.

### Evidence
- SRC_3670aa7c7878 | DLR.json | Site_name=='Weston Park' matches 341 records
- SRC_36c9e32d5795 | Analysis conventions | Mean Act_height across all 341 records is 7.54 m

## 4e70ec57-1f46-4342-a8b6-aca5e515927c

The feed is published by Transport Victoria, and the time zone to use for all stop times is Australia/Melbourne.

### Evidence
- SRC_179f38e05b94 | agency.txt | agency_name Transport Victoria, agency_timezone

## 4e8a831e-db7e-4c5f-ba2a-38c43fff3c52

No, you cannot cite that two-date decline as proof that an energy-efficiency retrofit worked. A simple comparison between two isolated calendar days without controlling for exogenous drivers such as outdoor weather, temperatures, operational occupancy, production schedules, or day-of-week effects cannot establish causal attribution.

### Evidence
- SRC_c895480d4a54 | MT_162 rows for 2012-06-18 and 2013-06-18 | two isolated snapshot dates without explanatory covariates
- SRC_320634154ffe | metadata | dataset provides raw power load without weather or

## 4e909e0b-34a7-4046-bc25-8e55cf2f88f7

With stammumfg=100 cm, the trunk circumference is 100 cm, yielding a calculated trunk diameter of 31.83 cm (100 / pi).

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | Tree 00008100_0014f10e stammumfg is 100 cm

## 4f8a6762-e487-4eff-a17e-1439774d3641

There are exactly 812,636 data rows in this supplied version 3 CSV (excluding the header line). You should not describe this as the number of real homes surveyed; they are synthetic physics-based EnergyPlus simulation configurations created by combinatorial sampling of archetype parameters, not real inspected residences.

### Evidence
- SRC_e962e3fc4df4 | file lines | 812,637 total lines representing header plus 812,636
- SRC_63cc71defad6 | SourceNote.txt | 'The study describes physics-based simulations using

## 4f9660d7-f3d2-4c7b-8f29-dcacafd1ca95

There are 4 Miners Cabins lettered beside the fire-engine house in block L (lettered A, B, C, and D). Their yellow fill indicates frame construction, and their '1 X' markings indicate 1 storey with a wood shingle roof; the 'X' denotes a shingle roof per the map key, not that the cabins are closed.

### Evidence
- SRC_cd7894632d0a | Sheet 2 Block L | Four Miners Cabins lettered A, B, C, D beside Fire Eng.
- SRC_78ae4e9d8616 | Sheet 1 Key | Yellow denotes frame; 1 denotes 1 storey; X denotes

## 4fa4902f-c43a-4276-bbbb-ffa11b703f8d

The average daily cnt is 4,584.82 rentals on working days versus 4,330.17 rentals on other days, based on the workingday flag.

### Evidence
- SRC_7824dbf4af25 | day.csv | Daily mean cnt: workingday=1 is 4,584.82; workingday=0 is

## 500b8f3b-c95a-498f-ac8a-94fde998e5f8

The stored centre is projected at EPSG:3879 x=25498468.916, y=6675083.217. In standard WGS84 geographic coordinates, this corresponds to Longitude 24.972404° E, Latitude 60.188577° N.

### Evidence
- SRC_022c9f4ad7d0 | properties_json | center_x=25498468.916, center_y=6675083.217 (WGS84

## 505ad393-7830-46d5-ac76-5d9eb921eafd

For 2018/2019, the formula P(kW) = S(kVA) × power factor gives 1,690,921.58 kW (1,708,346.72 kVA × 0.9898 = 1,690,921.58 kW).

### Evidence
- SRC_2c00a653a45a | row 42 | S = 1,708,346.72 kVA, power factor = 0.9898; P =

## 509b3d77-2779-4b59-acf8-6651158deb64

The join represents 3,011 enrichment links (edges), 2,476 unique CityGML Building records (start nodes), and 2,484 unique OSM objects (end nodes: OsmBuilding and OsmPOI).

### Evidence
- SRC_022c9f4ad7d0 | ENRICHED_BY edges | 3,011 edge rows
- SRC_022c9f4ad7d0 | distinct endpoints | 2,476 unique Building start nodes; 2,484 unique OSM end

## 50c85974-22e1-408e-8d20-0000b21a8a1f

No, the supplied dictionary does not support labeling Photovoltaic_Power in kW. In the ReadMe sheet (row 28), the unit for Photovoltaic_Power is explicitly given as 'kWh/year', indicating annual cumulative energy generation rather than instantaneous electrical power in kilowatts.

### Evidence
- SRC_89ab1f7a4441 | ReadMe sheet, row 28, col 4 | unit is explicitly 'kWh/year'
- SRC_89ab1f7a4441 | ReadMe sheet, row 28, col 5 | 'Photovoltaic_Power: Energy generated annually by

## 50e252e0-68ac-4ac1-a4c6-7b3863e53fde

For normalized temp 0.24, the Readme formula (temp*(39-(-8))-8) gives 3.28 °C, whereas the publisher metadata formula (temp*41) gives 9.84 °C, a discrepancy of 6.56 °C.

### Evidence
- SRC_9653e8986c3b | hour.csv | First row temp=0.24; yields 3.28 C (Readme) vs 9.84 C

## 524c7138-8db1-4a99-9267-a3c34deff6c4

There are 6 airport-bound N57 departures leaving Nilai Sentral from 07:00 up to 09:00: 07:05, 07:25, 07:45, 08:05, 08:25, and 08:45.

### Evidence
- SRC_625739440a7f | stop_times.txt | N57 departures from NS_57R at 07:05, 07:25, 07:45, 08:05

## 5266a198-becd-4f58-b04d-0b6ed0d281e5

No, the PDF and the coverage CSV do not agree on the borough code for L'Île-Bizard / Sainte-Geneviève. The coverage CSV (coverage.csv) assigns it code 22 (row 15), whereas the PDF documentation (dictionary.pdf, page 1) assigns it code 24 (the same code it assigns to Lachine).

### Evidence
- SRC_802b7f615d88 | row 15 | L'Île-Bizard / Sainte-Geneviève is assigned Numéro 22
- SRC_38ac8a9325e9 | page 1, Unité géographique | lists 'L’Île-Bizard-Sainte-Geneviève (24)'

## 52e3a554-e897-4d68-872f-0dd978231482

No. According to the dataset documentation, the 3D crown geometry is synthetically generated by scaling standard 1 m parametric templates based on whole-tree height, not surveyed in the field. It cannot be used as an accurate physical canopy clearance measurement.

### Evidence
- SRC_9695810b87c3 | sszBemerkungen | 3D crowns scaled from 1 m templates and are not measured
- SRC_d4e2d2d292c6 | ReadingGuide.txt | model geometries are not verified present-day physical

## 52e3ea7a-fc8e-4731-94a8-b68248fc6257

Metropolitan Police casualty records are explicitly e-scooter-flagged (escooter_flag=1), across 184 collisions. It should not equal the vehicle total: an e-scooter collision can involve uninjured riders, multiple injured parties, or non-rider casualties.

### Evidence
- SRC_65a39d9d2386 | casualty-2025.csv | 190 Met casualties with escooter_flag=1 across 184
- SRC_6ff2cf7300da | Analysis.md | Casualty, vehicle and collision are distinct counting

## 5368dab4-9404-4eca-84bc-0d772128861a

No. Converting electricity consumption (kWh) directly into tonnes of CO2 requires an official greenhouse gas emissions conversion factor (kg CO2e per kWh) for that fuel and reporting year.

### Evidence
- SRC_d438cf185918 | historic-monthly.csv | 2010 total represents kWh electricity consumption without

## 536d820d-99e2-4282-9878-c362e849295d

Assuming a circular crown whose diameter lies in the DCC 6–9 m Spread band, the crown area ranges from 28.27 m² (diameter 6 m, radius 3 m) to 63.62 m² (diameter 9 m, radius 4.5 m). Exactly 4,456 DCC records carry this band. Simply summing these circular areas would not give measured canopy cover because adjacent tree crowns frequently overlap (causing severe double counting), crowns are irregular polygons rather than perfect circles, and categorical interval bands do not represent measured spatial footprints.

### Evidence
- SRC_a9426f7d7b10 | DCC.json | Spread=='6-9m (Diameter)' is recorded for 4,456 records
- SRC_36c9e32d5795 | Analysis conventions | Circular crown area pi*(d/2)^2 gives range 28.27 m² to

## 538aff5b-c39d-4c0a-923b-04ef1a564ba3

In that 75 m circle around WD-10651, exactly 4 entries have a planting year of 2000 or later, which represents 33.33% of the 12 selected entries.

### Evidence
- SRC_6d18ee871a91 | pflanzjahr | 4 out of 12 records have pflanzjahr >= 2000 (33.33%)

## 53949fcf-9dc3-4002-95f9-db954b866796

For Eastern blocks, the 95th percentile of code-2 point Z is 9.86 m, and the admissible raster height difference p95 is 11.56 m. No, point Z is absolute elevation above sea level, whereas raster difference is height above ground.

### Evidence
- SRC_f0fbee606ae6 | survey.laz | Code-2 ground point elevation p95 is 9.86 m
- SRC_6341327af7f5 | surface.tif | Admissible DSM-DTM raster height difference p95 is 11.56 m

## 53989afc-5210-405f-98ae-3e289be5c5d2

For X1 = 0.98, X7 = 0.40 and X8 = 1, the spread between the largest and smallest Y1 across orientations is 0.27 (largest Y1 = 32.53 at X6 = 5 minus smallest Y1 = 32.26 at X6 = 2 and 3).

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 528-531 | Y1 range: 32.53 (X6=5) - 32.26 (X6=2,3) = 0.27

## 539eea94-8859-47f1-9050-8ac8958e1bd1

Harbour-crossing selects substantially more code-9 point records than Northern pocket. Exactly 712,739 code-9 point records fall within Harbour-crossing, compared with 282,068 code-9 point records in Northern pocket.

### Evidence
- SRC_f0fbee606ae6 | survey.laz | Harbour-crossing polygon selects 712,739 code-9 points
- SRC_157f7bbe36d1 | StudyAreas.geojson | Northern pocket polygon selects 282,068 code-9 points

## 54bf8891-5067-4f8a-931c-b2e0af56d50e

Exactly 35,136 rows carry a 2012 timestamp. This higher row count than a standard 365-day year is not evidence of duplicate readings, but reflects the fact that 2012 was a leap year with 366 days (366 days × 96 intervals/day = 35,136 rows).

### Evidence
- SRC_c895480d4a54 | year 2012 rows | exactly 35,136 rows spanning 2012-01-01 to 2012-12-31
- SRC_320634154ffe | additional_info.summary | 96 measures per day across leap year 2012

## 54cc3f4c-8d6f-43db-ba47-dc649495464b

The checklist comprises 23 total requirements, divided into 12 critical and 11 non-critical requirements. By chain of accessibility, reaching the stop (Access to stop) contains 7 requirements (5 critical CA.1-CA.5 and 2 non-critical NCA.1-NCA.2), while the stop itself contains 16 requirements (7 critical CS.1-CS.7 and 9 non-critical NCS.1-NCS.9).

### Evidence
- SRC_4007ccef1d66 | Table 3, p. 8 | 12 critical (5 access CA.1-CA.5, 7 stop CS.1-CS.7) and 11

## 5681338e-d065-411c-bd8d-819de2da3453

Holding every feature except X6 fixed creates exactly 192 matched groups (768 / 4 = 192). Yes, every single matched group includes all four recorded orientations (2, 3, 4, and 5).

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1 | 192 groups of 4 orientation settings covering all 768 rows

## 568f28d2-0503-4299-8c04-739e4cbaef2f

The authors marked the requirement (CS.5) as unmet because accessibility regulations specify exactly two horizontal bands of contrasting colour, 5 to 10 cm wide, positioned at heights of 0.70-0.80 m and 1.40-1.70 m from floor level. The installed bus shelters feature five horizontal stripes of smaller width than required, failing the technical standard.

### Evidence
- SRC_4007ccef1d66 | Results & Table 3, pp. 8, 11 | CS.5 requires two 5-10 cm wide contrasting horizontal

## 585a7a0d-238a-44eb-bd98-155733aa2f78

Park tree 00008100_00229f65 has both crown diameter and height recorded as zero. Zero measurements alone do not establish removal; they represent unrecorded or missing data.

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | Tree 00008100_00229f65 kronedurch=0, baumhoehe=0
- SRC_19438b79f2d9 | SourceGuide.txt | Do not reinterpret zero measurements as removal

## 59c283d8-8fbe-47f9-bba2-02dcdbb7ab1d

No, the paper does not support treating '0.45 cm +/- 2 cm' as a reliable construction specification. The printed unit 'cm' in Table 3 is an obvious typographical error for 0.45 m (45 cm +/- 2 cm), as 0.45 cm represents 4.5 millimetres, which is physically impossible for a functional bus shelter seat height clearance.

### Evidence
- SRC_4007ccef1d66 | Table 3 & Results, pp. 8, 15 | NCS.7 printed as 0.45 cm +/- 2 cm, a typographical error

## 5a6fdc12-8fa7-4a11-bd5d-f69cbeadfbb0

Neither series covers the calendar year: the 2024 gas series covers mid-May 2024 to mid-May 2025, while the electricity series covers February 2024 to January 2025.

### Evidence
- SRC_ca354360133e | Cover sheet, rows 4 and 11 | Gas 2024 covers mid-May 2024 to mid-May 2025
- SRC_ca354360133e | Cover sheet, row 11 | Electricity 2024 covers February 2024 to January 2025

## 5a7896d5-f097-438b-b9ee-7f8fb2775283

No, downloading the files in 2026 does not make the observations 2026 data. The inventory is derived from LiDAR elevation data from 2018 (DOM/DTM) for heights, and swisstopo swissTLM3D and municipal Baumkataster data from 2021 for tree positions.

### Evidence
- SRC_9695810b87c3 | sszBemerkungen | positions from 2021 swissTLM3D and GSZ, heights from 2018
- SRC_2af3e1e5670c | datenstand | snapshot date 202212151503

## 5affc88c-d748-4a5e-a23c-e02dbaf11868

No. Although La Trobe St (vic:rail:FGS_EN2) is marked wheelchair_boarding=1 in stops.txt, its only connecting link in pathways.txt is stairs (mode 2, 30 s). Under the study rule (modes 1, 5, 6, 7 only), no route without stairs exists from this entrance to platform 1.

### Evidence
- SRC_4777e72e4288 | pathways.txt | vic:rail:FGS_EN2 has only mode 2 (stairs) connection to
- SRC_acc30d17ad8d | ReadingGuide.txt | Step-free model permits modes 1, 5, 6, 7 only

## 5b0c8179-f6af-4637-8085-4a13eb1d98aa

Among the 10,175 DLR rows with blank Location text, exactly 32 records still contain a nonblank Site_name, while 10,143 records have both Location and Site_name missing together.

### Evidence
- SRC_3670aa7c7878 | DLR.json | Of 10,175 blank Location rows, 32 have nonblank Site_name
- SRC_36c9e32d5795 | Analysis conventions | Evaluation of co-missingness between geographic text

## 5bb6e3a7-2393-4da6-bcb0-0f28e9015506

The published cumulative net total increased by 70,308 trees (114,201 minus 43,893). This reconciles identically with the sum of the two intervening annual entries: 25,782 (2024) + 44,526 (2025) = 70,308.

### Evidence
- SRC_6eef62cb8980 | records.csv | 114,201 - 43,893 = 70,308 reconciles with 25,782 + 44,526

## 5c2a53c3-11cf-47c5-ac1d-c345cc0d7f1f

The excluded counts are: Stump: 118, Vacant tree pit: 40, and Unknown - Dead: 8 (total 166 excluded), leaving 16,069 records from 16,235. No, the remainder is an administrative screen, not a verified living-tree census.

### Evidence
- SRC_3670aa7c7878 | Common_nam field | Stump: 118, Vacant tree pit: 40, Unknown - Dead: 8
- SRC_36c9e32d5795 | Section 4 | Screening does not certify remaining records as living

## 5c65005b-1ba0-46f1-b7ac-31b241392bba

No, the Kenya study cannot be used to advise a resident on street-level step-free routing. Macharia et al. modeled macro-scale geographic travel time using cost-distance raster surfaces based on national road centerlines, land cover, and elevation. The model does not capture micro-scale urban street assets such as sidewalks, kerbs, steps, or street-side accessibility.

### Evidence
- SRC_4a8d9f329087 | Methods & Discussion, pp. 3-6, 17-18 | Macro-scale raster travel model based on road network and

## 5d428a4f-e736-430a-8969-024ecdfd7ce9

% of the supplied buildings (98 out of 100) have polygon footprints and can be included, leaving 2 buildings left out (the 2 point-only records).

### Evidence
- SRC_19befa46a111 | Buildings.geojson | 98 polygon geometries (98.00%); 2 point-only records left

## 5d8c502c-b3a1-44f8-b688-79c0a144fa72

Orientation X6 = 4 minimises the score S = (Y1 + Y2) / 2, achieving a minimum score of 32.66 ((32.49 + 32.83) / 2 = 32.66).

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, row 530 | X6=4 gives min score S=32.66 (Y1=32.49, Y2=32.83)

## 5d9abeb5-baba-4125-8e96-42074f3559f2

No, you cannot describe this as an inventory of every tree in Montréal, including gardens. The inventory is explicitly defined as municipal public-domain trees ('Domaine public'), covering street trees and public park/square trees managed by the city; private trees in residential gardens and backyards are entirely excluded.

### Evidence
- SRC_38ac8a9325e9 | page 1, Description | Collection des donnees des arbres de propriete
- SRC_38ac8a9325e9 | page 3, Propriété | classifications restricted to municipal, shared public

## 5f4214ba-e320-470b-80e9-f53564d45ba3

In West Midlands, 727 casualties were under 16 (ages 0 to 15 inclusive). Age was missing in 125 records, and exactly 10 casualties had age recorded as zero.

### Evidence
- SRC_65a39d9d2386 | casualty-2025.csv | 727 under-16 casualties, 125 missing age (-1), 10 age
- SRC_6ff2cf7300da | Analysis.md | Age -1 is missing, keep age 0 as valid recorded age

## 5f8d6e69-a665-4e70-a3cc-e39083992323

Yes, it matters critically: private pamphlets alone produced no consumer response until large public station signs announced GPS tracking, creating a credible public signal. Speeding alerts among the lowest-performing companies fell by 25%.

### Evidence
- SRC_78771532494d | Page 25 (printed 23) | Public banners required to activate pamphlet impact; 25%

## 5fe569fc-5b53-4f0f-a1e3-0f608a945aea

Excluding the 1,568 rows labelled 'ausserhalb Stadtgebiet' in the quartier field leaves 79,574 register records (81,142 total minus 1,568 excluded). No, this tabular label does not substitute for a geometric boundary overlay.

### Evidence
- SRC_6d18ee871a91 | register.geojson | 1,568 rows with quartier 'ausserhalb Stadtgebiet'; 79,574

## 5fece190-b44d-415c-9c65-c9e5fdfa723d

Exactly 20,342 simulation rows meet this shortlist (Historical weather, Terraced type, Renewable_Energy_Usage Yes, HVAC_Efficiency ≥ 3.5, Wall_Insulation_U-Value ≤ 0.35).

### Evidence
- SRC_e962e3fc4df4 | query criteria on all records | exactly 20,342 simulation configurations satisfy all 5
- SRC_63cc71defad6 | SourceNote.txt | rows represent parametric simulation configurations

## 605fad4c-9bcf-491d-90f4-204eea7804c1

The 10/11 claims figure is 64,385.72 to two decimal places. No, that does not make it an invalid count of unique households, because the metric is defined as an average of claims across months in the year, which naturally produces a fractional arithmetic mean.

### Evidence
- SRC_023c01f251ef | row 4 | 10/11 value is 64,385.72 (monthly arithmetic average)

## 629669a8-0e9e-4f32-a081-3751a4c9eae7

There are exactly 17,379 hourly records in hour.csv. That is 10 records fewer than the catalogue's stated count of 17,389 records.

### Evidence
- SRC_9653e8986c3b | hour.csv | Exact row count is 17,379, differing by 10 from catalogue

## 62cce95b-4bf8-4c8d-bce4-4310a6faabd2

No, a 1600 kW cap would not cover the combined reported power of MT_125, MT_162 and MT_200 at every label on 16 January 2012. The largest excess above the cap is 5.64 kW, occurring at the time label 2012-01-16 18:45:00 (where combined power reaches 1,605.64 kW).

### Evidence
- SRC_c895480d4a54 | timestamp '2012-01-16 18:45:00' | combined power is 1,605.64 kW, exceeding 1600 kW by 5.64
- SRC_320634154ffe | variable_info | values are float consumption in kW

## 62f14f1c-a218-4ad5-8fd2-356fc21de4e6

Using the focus roof's top-down projected 2D area of 69.1 m² (69.059 m²) instead of the true LoD 2.2 3D roof surface area of 85.1 m² (85.127 m²) misses 16.1 m² of roof surface, which is an 18.9% omission in percentage terms ((85.127 - 69.059) / 85.127 = 18.88%).

### Evidence
- SRC_535ab8cab643 | CityObjects NL.IMBAG.Pand.0503100000004563 | 3D roof area 85.1 m² vs 2D top-down area 69.1 m², missing

## 63004a12-c16e-4a51-843a-b913e418c071

The priority order by largest population share outside one hour under Scenario 7 is: 1. Wajir at 75.79% (100 - 24.21%), 2. Garissa at 64.65% (100 - 35.35%), and 3. Mandera at 59.28% (100 - 40.72%).

### Evidence
- SRC_f1eb6591088a | kenya.html / kenya.pdf, Table 3, page 14 | Wajir outside: 75.79%, Garissa outside: 64.65%, Mandera

## 634441d4-dbab-4d2a-8af7-fddc9ca9966d

Yes. cnt strictly equals casual plus registered across all 731 rows in day.csv and all 17,379 rows in hour.csv with 0 mismatches.

### Evidence
- SRC_7824dbf4af25 | day.csv | cnt == casual + registered holds for all 731 rows
- SRC_9653e8986c3b | hour.csv | cnt == casual + registered holds for all 17,379 rows

## 65723dc8-1570-43a3-9105-d0fe5fdb0400

No, the two figures measure different concepts with different samples. The 83.8% figure (503 / 600, Table 3) measures the proportion reporting that identified green spaces have lost or are losing greenness, restricted only to respondents with green space available in their neighbourhood. In contrast, 33.6% (643 / 1,914, Table 5) measures the proportion across the entire survey sample who perceive green spaces in the neighbourhood are depleting.

### Evidence
- SRC_1613187ceffd | Tables 3 & 5, pp. 8, 11 | 83.8% (503/600) evaluated among available-greenspace

## 6590af32-fc29-4938-af66-f2357003950b

Filling the internal hole would overstate the footprint by 37.49 m² (exterior boundary area is 362.88 m² compared to the net polygon area of 325.40 m²).

### Evidence
- SRC_19befa46a111 | 2NFE43TWFY9K | Interior ring hole area is 37.49 m2 (362.88 m2 gross vs

## 65aae79b-da56-4e5b-a238-6044443bc8ce

No, we cannot publish a combined mean tree height by averaging DCC Height-band midpoints with DLR Height values because the two inputs are fundamentally incompatible. DCC records height as broad categorical interval bands (with an open-ended 'Over 25m' band), whereas DLR records height as numeric values (ordinal codes in Height and continuous meters in Act_height). Averaging synthetic midpoints with discrete codes or continuous measurements conflates disparate measurement scales.

### Evidence
- SRC_a9426f7d7b10 | DCC.json | Height uses broad interval bands ('05 to 10m', 'Over 25m')
- SRC_3670aa7c7878 | DLR.json | Height uses discrete integer codes and Act_height uses

## 65c108a6-5076-4888-b8cb-e7a16890e87d

The destination arrival of 27:49 corresponds to 2026-11-07 16:49:00 UTC (16:49 UTC on 7 November 2026), subtracting Melbourne's 11-hour daylight saving offset (AEDT, UTC+11) from 03:49 on 8 November 2026.

### Evidence
- SRC_d06cdc5bef2e | stop_times.txt | Trip 02-BEG--74-T2-3084 arrival_time 27:49:00 at stop
- SRC_179f38e05b94 | agency.txt | Timezone Australia/Melbourne (UTC+11 in November DST)

## 6644b254-578e-45bc-958b-82afa3a42abb

Assuming panels utilize 60% of the 148.72 m² coordinate-derived sloping roof surface (89.23 m² of panel area) at 200 Wp/m², the screening peak capacity is 17.8 kWp (17.85 kWp).

### Evidence
- SRC_022c9f4ad7d0 | nodes (GeometryRing) | Total 3D roof area 148.716 m² * 0.60 * 200 Wp/m² =
- SRC_37c01579003b | Section 3 | Screening capacity calculation parameters

## 6676a336-d798-47ae-bf5b-9df552cb4831

Swan Leisure (ID 448, Current Rating C3) is the only entry in the 2025 file with no Previous Rating value (blank). This missing entry does not establish that this is its first ever certificate or that the building itself is newly built; it merely reflects that no prior rating was recorded in this municipal snapshot when the leisure centre was added to the DCC tracking register.

### Evidence
- SRC_cbb06cd08102 | Row 23 (Swan Leisure) | Previous Rating is blank / null with Current Rating C3
- SRC_965feae5515b | Calculation conventions | Missing historical attribute does not establish

## 6705ba92-037d-46a7-9974-448a3958be9e

Across the complete point file (24,049,593 total points), there are exactly 9,270,522 records with code 2 (ground) and 5,169,935 records with code 9 (water). Code 2 records represent exactly 38.55% of all point records in the file.

### Evidence
- SRC_f0fbee606ae6 | survey.laz | 9,270,522 points have code 2 and 5,169,935 points have
- SRC_4d4d5999b8ba | Analysis definitions | Ground points (code 2) constitute 38.55% of total survey

## 675135cc-0a6d-49b4-8774-c33cdc0cc064

Exactly 0 rows have a Simple_Building_Energy_Rating that disagrees with the first letter of Building_Energy_Rating; across all 812,636 rows, they are in 100% agreement. Agreement does not prove that these are official certificates for real addresses; the source files describe synthetic physics-based EnergyPlus archetype simulation runs, not certified municipal address records.

### Evidence
- SRC_e962e3fc4df4 | all 812,636 rows | Simple_Building_Energy_Rating matches the first letter of
- SRC_63cc71defad6 | SourceNote.txt | 'The study describes physics-based simulations using

## 67693a5a-f893-4859-a3ce-fe3fae33cb5a

No, this export cannot be described as an as-built record. The file explicitly supplies the project-phase label 'Eelprojekt' (preliminary design phase), rather than an as-built construction record.

### Evidence
- SRC_9d189c949620 | IfcProject, Phase | project phase is explicitly declared as 'Eelprojekt'

## 69b883f7-9a9a-41ce-a1d3-b7ba86f6619f

Tree WD-13735 (feature index 68, objectid 69) fails geometry validation in EPSG:2056. No, you should not quietly drop that row; the competition guidelines and reading guide explicitly instruct not to silently repair or drop invalid geometries.

### Evidence
- SRC_abecc73b3d4f | baumnummer=WD-13735 | invalid polygon geometry in EPSG:2056
- SRC_d4e2d2d292c6 | ReadingGuide.txt | do not repair invalid geometries or silently drop them

## 69df102e-4242-4f81-b38a-0916e9bd8076

Dropping records marked withheld or assigned class 7 (low noise) or class 18 (high noise) removes exactly 2,178,672 records, leaving 4,194,400 records remaining in the tile. Your colleague's method of adding the withheld count (2,178,672) to the noise counts (20,748 for class 7 and 2,143,054 for class 18) does not work because it double-counts: 2,163,802 noise points are already flagged as withheld in the file's point flags.

### Evidence
- SRC_43a81f2c544c | points array | 2,178,672 points flagged withheld or class 7/18
- SRC_736da2a3bcf3 | Teaching grids & point flags | 'Point flags and classifications are separate fields...

## 6a0c9fc4-2aab-4589-914a-8797c2a32c4f

For the 22 common buildings across 2023 and 2025, the simple building average electricity intensity was 165.42 kWh/m²/yr in 2023 and 173.41 kWh/m²/yr in 2025 (a +4.83% increase), whereas the floor-area-weighted average was 193.30 kWh/m²/yr in 2023 and 191.04 kWh/m²/yr in 2025 (a -1.17% decrease). They do not tell the same story: the unweighted simple mean rose due to increases in several smaller buildings, while the portfolio-weighted intensity fell due to efficiency improvements in larger facilities.

### Evidence
- SRC_132890ec7ad3 | certificates-2023.csv | Common cohort simple mean is 165.42 kWh/m² and weighted
- SRC_cbb06cd08102 | certificates-2025.csv | Common cohort simple mean is 173.41 kWh/m² (+4.83%) and

## 6a3f0926-6fb3-4d59-98be-db5c8bad264e

For BK_WD-10651, the supplied Stamm geometry has a vertical extent of 4.50 metres (Z range 426.92 m to 431.42 m). This is substantially smaller than the whole-tree height attribute of 20.0 metres (hoehe_baum_total), because Stamm represents only the trunk/stem part rather than the full tree height.

### Evidence
- SRC_3f651df50a11 | BK_WD-10651 | Stamm geometry vertical span is 4.50 m (426.92 m to
- SRC_3f651df50a11 | hoehe_baum_total | whole-tree height attribute is 20.0 m

## 6a453029-bb63-428b-99a3-d53c19ba7cd7

The average recorded building height is 13.59 metres across 2,972 records with measured heights; exactly 8 Building records are missing height values.

### Evidence
- SRC_022c9f4ad7d0 | nodes table, properties_json | 2,972 non-null measured_height values (mean = 13.59 m)
- SRC_022c9f4ad7d0 | nodes table | 8 Building records have missing/null height properties

## 6b837e1a-d1a3-40d4-a8db-b4bdbcec7547

No, the station-level flag 0 does not settle access: the two rail platforms (12263 and 12264) explicitly declare wheelchair_boarding=2 (inaccessible), while the replacement bus stop (26194) declares wheelchair_boarding=1 (accessible). Stop-level values override the station default.

### Evidence
- SRC_9d999a4195e2 | stops.txt | Heyington platforms 12263/12264 have flag 2, bus stop

## 6bacba06-7493-4abb-820a-e94f7a3b28a2

For CSV line 3, adding Interior_Lighting_Energy (319.98 kWh) and Interior_Equipment_Energy (2,335.50 kWh) and subtracting Photovoltaic_Power (1,233.25 kWh) yields 1,422.23 kWh. This does not reproduce Total_Electricity_Energy (reported as 1,483.88 kWh), leaving a gap of -61.65 kWh (calculated is 61.65 kWh below reported). We cannot assign this gap to a specific missing component because parasitic HVAC electricity (fans/pumps) is not disaggregated in the table.

### Evidence
- SRC_e962e3fc4df4 | line 3 | Lighting=319.98, Equipment=2335.50
- SRC_89ab1f7a4441 | ReadMe sheet, rows 25-29 | descriptions define annual component usages without

## 6bcde794-45f9-4050-8bb0-b3a950921e42

Under-16 casualties represent 11.99% of all 6,061 West Midlands casualties (727 / 6,061), and 12.25% of the 5,936 casualties with known ages (727 / 5,936).

### Evidence
- SRC_65a39d9d2386 | casualty-2025.csv | 727 / 6061 is 11.99% of all casualties; 727 / 5936 is

## 6bf68aff-e5be-4b75-8cb5-a0c24fbbcff0

No, you cannot reach KLIA2 by 08:45; if the 07:30 N50 arrives 3 minutes late at 08:18, the 8-minute transfer rule requires departure from Nilai Sentral at or after 08:26, missing the scheduled 08:25 N57 (only 7 minutes transfer). You must take the next connection, the 08:45 N57, which arrives at KLIA2 at 09:05.

### Evidence
- SRC_625739440a7f | trips.txt | Arrival at 08:18 leaves only 7 min to 08:25 N57 (< 8 min

## 6c3d4728-148b-44cc-b895-0fb0468bddec

Worksheet rows 26 (Y1=6.07, Y2=10.90) and 28 (Y1=6.01, Y2=10.94) tie at alpha = 0.40. For alpha < 0.40, row 26 is preferred (giving a lower score because it has lower Y2); for alpha > 0.40, row 28 is preferred (because it has lower Y1).

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 26 & 28 | row 26 (6.07, 10.90) and row 28 (6.01, 10.94) tie at

## 6c65faf4-e945-43fd-a168-074c8d017147

No, these pages cannot be treated as a complete building inventory; they represent a capped API query extract. Page A reports 60 matches (numberMatched: 60) and Page B reports 58 matches (numberMatched: 58), with each returning only 2 to 3 feature records and providing 'next' pagination links for remaining data.

### Evidence
- SRC_535ab8cab643 | metadata | numberMatched=60, numberReturned=3 with 'next' pagination

## 6ccf53c8-5cb9-44c0-b94c-8e1462c1a0c9

The Arizona Brewery is located on Sheet 2 on the south side of Allen Street between Fifth and Sixth Streets (just east of Fifth Street). Its fill color and labeling indicate Adobe construction (brown fill labeled Adobe per the Sanborn key).

### Evidence
- SRC_cd7894632d0a | Sheet 2 Allen Street | Arizona Brewery located on south side of Allen Street
- SRC_78ae4e9d8616 | Sheet 1 Key | Brown fill indicates Adobe construction

## 6d57ac5d-6dba-43e9-a83a-57a659773b9f

There are 30 entries marked Ancient (Ruin) and 120 marked Over Mature (In natural decline). No, these categorical life-stage classes cannot be averaged to report an average age in years.

### Evidence
- SRC_a9426f7d7b10 | DCC.json | Age field: 30 Ancient (Ruin) and 120 Over Mature (In

## 6dce37d5-973b-45be-be55-2d7c79508b27

No, there is no arithmetic contradiction: 11.4 TB/month multiplied by 12 months equals 136.8 TB, which rounds to 137 TB. However, the report cautions that measurement methods varied over time, so the graph cannot prove growth.

### Evidence
- SRC_bcf6d961527d | Section 3.1, page 12 | 11.4 TB monthly average * 12 = 136.8 TB (~137 TB)
- SRC_bcf6d961527d | page 12 | Caution on measurement variation over time

## 6e23617a-ea38-4504-aa24-f13f77b73ef9

No, exact property-name matching would not reliably join them. The requirements workbook specifies '720_Köetav-pind' (with a hyphen), whereas the IFC export names the property '720_Köetav_pind' (with an underscore) in property set AR_Ruum. To handle the mismatch, you must normalize punctuation or match by numeric property code prefix ('720').

### Evidence
- SRC_2b362a842800 | Lisa-1-UBN sheet AR_Ruum, row 14 | required name '720_Köetav-pind'
- SRC_9d189c949620 | AR_Ruum | exported property name '720_Köetav_pind'

## 6f153d11-7949-472b-8630-67ae37cf72d2

In the inventory, 'H' stands for 'Hors rue' (off-street trees situated in parks, medians, and public squares) and 'R' stands for 'arbre de Rue' (street trees planted along road rights-of-way). Neither represents a height category; height is not classified by H or R.

### Evidence
- SRC_38ac8a9325e9 | page 2, Invent | 'H pour Hors rue' and 'R pour arbre de Rue'
- SRC_0de361fa3c73 | INV_TYPE column | categorises trees as R or H

## 701a5247-54c4-49ad-9203-373c79467ea9

No, Table 2 does not show a finer grid: spatial resolution remains unchanged at 5 km for satellite radiation (SARAH-3) and 31 km for reanalysis radiation (ERA5).

### Evidence
- SRC_bcf6d961527d | Table 2, page 15 | Satellite (SARAH-3): 5 km unchanged
- SRC_bcf6d961527d | Table 2, page 15 | Reanalysis (ERA5): 31 km unchanged

## 70257725-5800-42d0-a7bd-4333572bee3e

No, electricity connectivity and under-five mortality were not both measured in 2019; electricity connectivity (SDG 7.1.1) was measured in 2019, while under-five mortality (SDG 3.2.1) was measured in 2014. Under-five mortality was the single indicator with a non-significant correlation with spatial access to urban centres (p = 0.0834), whereas electricity was significant.

### Evidence
- SRC_4a8d9f329087 | Table 2 & Results, pp. 11, 13 | Electricity measured in 2019; under-five mortality

## 70af7ec3-d8d2-4410-93b9-03db53278e24

Green denotes 'Specials' (specially hazardous risks or industrial occupancy hazards), not vegetation or open space. It represents built insurance hazards, so it cannot be used to calculate park or tree-cover totals.

### Evidence
- SRC_78ae4e9d8616 | Sheet 1 Key | Green tint denotes 'Specials' (specially hazardous

## 70c29c7b-c86a-4f17-994a-4c9296016a36

There are 15,962 rows and 15,824 distinct ID values. Exactly 22 ID values occur more than once, and an ID-only deduplication would discard 138 rows (15,962 - 15,824).

### Evidence
- SRC_a9426f7d7b10 | ID column | 15,962 rows, 15,824 distinct IDs, 22 repeated IDs, 138

## 70c7007e-b1f6-4bc1-8f1b-d194678c3797

For X1 = 0.74, X7 = 0 and X8 = 0, orientation code 4 has the lowest Y1 with a value of 6.01, and orientation code 2 has the lowest Y2 with a value of 10.90.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 24-27 | min Y1=6.01 at X6=4; min Y2=10.90 at X6=2

## 714cbc1b-8f9f-40ac-bf99-5ec7b136a61f

Woodland relation 76186 is tagged with access=yes, indicating general public right of access under Finnish everyman's right (jokamiehenoikeus). However, this access tag does not establish that the woodland is legally protected: statutory nature conservation protection requires formal legal designation (such as boundary=protected_area or IUCN protect_class), neither of which is present in the record.

### Evidence
- SRC_022c9f4ad7d0 | nodes (osm:relation/76186) | other_tags contains access=yes and
- SRC_fe6123dfaea6 | Attribution | OpenStreetMap tags record physical access permissions

## 720e41c9-ca3e-467d-995b-0e0fb77546a6

Residential gas use was 10,676.2 kWh per delivery point in Île-de-France in 2023, calculated by dividing total residential consumption of 24,748,592.78 MWh by 2,318,107 delivery points.

### Evidence
- SRC_caab194617f5 | ILE-DE-FRANCE 2023 Résidentiel | Consumption: 24,748,592.78 MWh, Points: 2,318,107
- SRC_caab194617f5 | ILE-DE-FRANCE 2023 Résidentiel | Per point: 10,676.2 kWh

## 7278acdc-d691-4adc-88fc-7019be3bd9a4

No, we cannot assign Montréal-Nord records to their nearest bus stop using just the coordinates supplied in that borough file. The coordinate columns X and Y in north.csv are completely unpopulated (100% NaN with 0 valid coordinate entries), making spatial proximity analysis impossible from that file alone.

### Evidence
- SRC_ed743ed98277 | X and Y columns | 0 valid values across all 11,158 rows (all null/NaN)
- SRC_ed743ed98277 | table schema | spatial geometry columns are unpopulated in this native

## 7320ef84-d64d-4174-aff6-c85f158d5ea0

Applying the first record's Domestic_Hot_Water_Usage rate of 0.5 L/(m²·day) to a 160.5 m² building yields exactly 80.25 litres per day. Over 365 days, this implies 29,291.25 litres per year.

### Evidence
- SRC_e962e3fc4df4 | line 2, Domestic_Hot_Water_Usage | rate is 0.5 liter/m²/day
- SRC_89ab1f7a4441 | ReadMe sheet, row 13 | daily volume per unit area

## 73266d38-1194-4260-9a05-5cd77e0cde03

In the consolidated file (current.csv), there are exactly 140 blank (missing/NaN) diameter values, and exactly 383 recorded values at or below zero (including zero and negative numbers).

### Evidence
- SRC_0de361fa3c73 | DHP column | exactly 140 missing/NaN entries; exactly 383 entries have
- SRC_38ac8a9325e9 | page 2-3 | DHP represents trunk diameter at breast height

## 7357a6a2-b1cc-407e-a4ab-381869d4bd2e

Yes, a trim-aware check finds missing Site_name text: SQL reports 0 nulls because empty strings are stored, but trimming whitespace reveals exactly 10,143 missing (blank) Site_name records, leaving 6,092 nonblank records.

### Evidence
- SRC_3670aa7c7878 | DLR.json | SQL IS NULL returns 0, while trimmed Site_name==''
- SRC_36c9e32d5795 | Analysis conventions | Trim-aware validation distinguishes empty whitespace

## 73c301d2-20f9-4828-9f3a-56aafd6f5a8f

No. All 7,683 rows in the Outremont export have an empty/null INV_TYPE field, so a street-versus-off-street breakdown cannot be derived from INV_TYPE.

### Evidence
- SRC_18ad7d6486a3 | outremont.csv | all 7,683 rows have null INV_TYPE

## 748e2730-e33b-400b-8134-546047cdf1b8

In Scenario 7, 75.79% of Wajir's population is outside the one-hour zone, with an uncertainty range of 72.77% to 78.53% (derived from 24.21% [21.47%–27.23%] within 1 hour).

### Evidence
- SRC_f1eb6591088a | kenya.html / kenya.pdf, Table 3, page 14 | Wajir Scenario 7 within 1 hour: 24.21% [21.47%-27.23%]
- SRC_f1eb6591088a | Calculation | Outside 1 hour: 100 - 24.21 = 75.79% [72.77%-78.53%]

## 74b88ae4-e699-4ec5-8365-c2f57953b96b

Yes, the combination of INV_TYPE and EMP_NO uniquely identifies every single row in this consolidated snapshot; an exact duplicate check reveals exactly 0 duplicate pairs across all 336,295 records.

### Evidence
- SRC_0de361fa3c73 | subset ['INV_TYPE', 'EMP_NO'] | 336,295 unique pairs with 0 duplicates
- SRC_38ac8a9325e9 | page 2 | 'EMP_NO : Numérotation correspondant à l’emplacement de

## 7502cb43-2364-4b9b-93e7-a0709d9acf8a

The published 2025 cumulative entry stands at 114,201, which is 14,201 trees above the 100,000 benchmark, representing 114.20% of the target.

### Evidence
- SRC_6eef62cb8980 | row annee=2025, solde_net_cumule | Cumulative total 114,201 vs 100,000 benchmark

## 75a152e3-5bb3-4cb1-af98-e702161c6cfb

For MT_162, total electricity energy on 18 June 2012 is 7,531.02 kWh (sum of 30,124.08 kW / 4), and on 18 June 2013 is 6,812.83 kWh (sum of 27,251.31 kW / 4). This represents a percentage change of -9.54% from the 2012 baseline (an absolute decrease of 718.19 kWh).

### Evidence
- SRC_c895480d4a54 | date 2012-06-18, MT_162 | 96 quarter-hour power values sum to 30,124.08 kW
- SRC_c895480d4a54 | date 2013-06-18, MT_162 | 96 quarter-hour power values sum to 27,251.31 kW

## 76114296-9a50-4c3f-b5b6-508671a9a4d3

The two-dimensional straight-line distance between the stored centre of parking relation 14189463 (25498657.8, 6674578.1) and the stored centre of the Lautatarhankatu 10 office building (BID_d3926519-85df-4b0f-9382-b717628195bb at 25498468.9, 6675083.2) is 539.3 m (or 534.4 m to the street address node). This straight-line distance cannot be quoted as the walking distance because pedestrians must follow the physical street and sidewalk network around blocks and obstacles, resulting in a longer journey.

### Evidence
- SRC_022c9f4ad7d0 | nodes (osm:relation/14189463) | center_x=25498657.80, center_y=6674578.07
- SRC_022c9f4ad7d0 | nodes (BID_d3926519-85df-4b0f-9382-b717628 | center_x=25498468.92, center_y=6675083.22 yields

## 76163b71-e58f-4f82-9914-9d10989d2637

Dividing the 17/18 average FBE claims (103,378) by 2017/2018 customer accounts (768,064) gives 13.46%. This is not a proven coverage rate among eligible households because the denominator encompasses all customer classes (including commercial and industrial accounts) while excluding unmetered informal households, rather than representing strictly eligible indigent households.

### Evidence
- SRC_023c01f251ef | row 11 | 17/18 claims = 103,378
- SRC_2c00a653a45a | row 41 | 2017/2018 accounts = 768,064 (ratio 13.46%)

## 76b2cf40-48e9-43a5-96e8-b289e6e33f61

No. The download cannot be labeled 'all buildings in Lille' because it is a sample query extract of 100 buildings, not an exhaustive census of all buildings in the commune.

### Evidence
- SRC_c49f7085fa41 | Records.json | 100 building records representing a sample cohort, not

## 76e8dde8-8a64-45b2-aa67-27a887be01d0

The dashboard should show 81% relative humidity, derived by multiplying the normalized value hum=0.81 by 100.

### Evidence
- SRC_9653e8986c3b | hour.csv | First row hum=0.81 represents 81% relative humidity

## 770b31bf-26e9-4f8b-8b77-bf5b3b5044a0

There are 17 building visits. Those 17 buildings have a combined 41 address links, yielding a total budget of €3,680 (17 × €120 + 41 × €40 = €2,040 + €1,640).

### Evidence
- SRC_c49f7085fa41 | Records.json | 17 buildings with >1 address, summing to 41 address links

## 77a19e2e-ec71-477e-bee0-8e2794b762e4

No. Although Christmas Day 2012 was a Tuesday (weekday 2), it is flagged holiday=1 and workingday=0, so it is recorded as a non-working day.

### Evidence
- SRC_7824dbf4af25 | day.csv | 2012-12-25 has holiday=1 and workingday=0

## 78088205-9547-4e76-acae-a70afc6e0b5a

No, its inclusion in the public tree inventory does not establish council ownership or public access; Tree_locn explicitly notes 'Back Garden of neighbouring hse', indicating private property surveyed for municipal recording.

### Evidence
- SRC_3670aa7c7878 | Tree_code 607 | Tree_locn='Back Garden of neighbouring hse'
- SRC_36c9e32d5795 | Section 1 | Inventory resources are not an asserted census of

## 78c765f9-ce5a-4215-9be0-178278627d02

No, you cannot assume all 24 pairs are present. Exactly 16 distinct (X7, X8) pairs occur. Distribution code 0 occurs only when X7 = 0 (the unglazed building condition); for all nonzero glazing areas (X7 = 0.10, 0.25, 0.40), X8 takes values 1 to 5.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, columns G & H | 16 distinct (X7, X8) combinations; X8=0 occurs only when

## 79b9a1c9-14ff-460c-bfb8-e3b4666b3f32

For the Accra briefing, the household interviews should be dated January 2022, when data collection took place across the metropolitan area. The latest NDVI satellite observation should be dated 13 August 2020 (2020/08/13), which was the capture date of the most recent cloud-free Landsat 8 image.

### Evidence
- SRC_1613187ceffd | Methods, pp. 4-5 | Household survey conducted January 2022; latest Landsat 8

## 79c5834d-c34e-49e9-a797-2cf411182019

No, the horizontal body footprints of rooms 3-1 and 3-3 do not touch. Their shortest planar separation is 0.12 metres (120 mm partition wall thickness). No, this geometric gap across a partition wall does not establish a usable walking route.

### Evidence
- SRC_9d189c949620 | IfcSpace 3-1 & 3-3 Body geometry | shortest planar separation 0.12 m across partition wall

## 7b96f9b6-3662-4fad-8181-8023c7ba8517

Exactly 18 Poor DCC records have no height band. No, the tall-height screen should not treat unknown heights as measured zero-height trees.

### Evidence
- SRC_a9426f7d7b10 | DCC.json | 18 Poor records have null/blank Height
- SRC_36c9e32d5795 | Analysis.md | Unknown height does not satisfy height criteria; not a

## 7c4fff15-32d3-44a6-aa13-6659f186e5b4

No, the survey does not show that women had a 6.92 times higher probability of using green spaces; the reported metric is an odds ratio (OR), which cannot be interpreted directly as relative risk or probability. The 6.92 figure is the adjusted odds ratio (AOR = 6.92, 95% CI: 3.13-15.26) from multivariable logistic regression, adjusted for district population density, district income level, and neighbourhood greenness.

### Evidence
- SRC_1613187ceffd | Table 6, pp. 9, 12 | Female green space use adjusted odds ratio AOR=6.92 (95%

## 7d20894b-e4bc-45eb-8b95-4b6bb4d262f4

Requiring Y2 ≤ 11, worksheet row 28 has the smallest Y1, with responses Y1 = 6.01 and Y2 = 10.94.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, row 28 | minimum Y1=6.01 with Y2=10.94 <= 11

## 7d5799b2-65da-41ce-87fc-b23eebe85767

Capping the combined reported power of MT_125, MT_162 and MT_200 at 1250 kW on 16 January 2012 removes exactly 2,888.41 kWh of energy. Across the 61 intervals that exceed 1250 kW, the power excess sums to 11,553.64 kW, which divided by 4 gives 2,888.41 kWh.

### Evidence
- SRC_c895480d4a54 | date 2012-01-16, MT_125+MT_162+MT_200 | 61 intervals exceed 1250 kW; power excess sum is
- SRC_320634154ffe | additional_info.summary | conversion of quarter-hour kW excess to kWh requires

## 7dd4a2f7-5084-4ff9-afb1-2e9d9c00ca98

No, subtracting the two counts is not a valid estimate of removed trees. The history file contains historical records spanning different timeframes and administrative systems, including records from boroughs or years not integrated into the current consolidated snapshot, so direct subtraction confounds spatial coverage differences with biological tree loss.

### Evidence
- SRC_6df6aac073d6 | history dataset | contains 375,064 distinct identifier pairs across
- SRC_0de361fa3c73 | consolidated snapshot | contains 336,295 current rows reflecting only active GDV

## 7ebfcde9-f954-44b1-bcc0-6890102a40c3

Park tree 00008100_0014f10e has recorded diameter 7.0 m (radius 3.5 m). The circular disc area is 38.48 square metres (pi * 3.5^2).

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | Tree 00008100_0014f10e recorded crown diameter 7.0 m

## 7ed885b2-f4f4-43b6-a461-9d6b6dfa71d7

has the lowest daily cnt with 22 rentals and 1 recorded hourly row. No, missing hourly rows cannot be read as proof that the service was closed for the rest of that day.

### Evidence
- SRC_7824dbf4af25 | day.csv | Lowest daily cnt is 22 on 2012-10-29
- SRC_9653e8986c3b | hour.csv | Only 1 hourly row recorded for 2012-10-29

## 7fe12ae7-c3af-47b2-ba34-1cb522e66608

No, they moved in opposite directions: sales fell by 1.99% (from 10,186.83 GWh to 9,984.29 GWh) while purchases grew by 1.32% (from 11,036.26 GWh to 11,182.25 GWh). The reported loss share rose by 3.01 percentage points (from 7.70% to 10.71%).

### Evidence
- SRC_2c00a653a45a | rows 2014/2015-2015/2016 | Sales: -1.99%, Purchases: +1.32%
- SRC_2c00a653a45a | column Percent loss (%) | Loss share rose from 7.70% to 10.71% (+3.01 pp)

## 8037ac50-eaff-491a-836e-afcfa37e7507

There are 19 buildings in the queue with no address at all, and 17 buildings in the queue with an address but missing at least one ban_id.

### Evidence
- SRC_c49f7085fa41 | Records.json | 19 records have empty addresses; 17 have addresses with

## 812a8e8e-ff16-44fe-a8a8-072933dac94e

No, we should neither record its roof height as zero nor drop its roof from the model. 3DBAG defines roof elevations through percentile height attributes (b3_h_dak_50p = 9.47 m, b3_h_dak_70p = 9.51 m, b3_h_dak_max = 9.79 m); b3_h_nok is null simply because the roof lacks a single sharp pointed ridge line, not because roof elevation is absent.

### Evidence
- SRC_a3f4365c0e45 | CityObjects NL.IMBAG.Pand.0503100000004561 | b3_h_nok is null but b3_h_dak_50p=9.47m and

## 81ab7dfe-339e-41de-b284-13003750fb76

Comparing annualised heating-plus-electricity energy proxies from 2023 to 2025: across every listed row, energy proxy increased by +22.57% (from 37,573,009.07 kWh across 22 buildings in 2023 to 46,053,632.59 kWh across 42 buildings in 2025). However, tracking only the constant common cohort present in all three files, energy proxy decreased by -5.11% (from 37,573,009.07 kWh to 35,653,481.56 kWh). The apparent portfolio increase is entirely an artifact of adding 20 new facilities to the 2025 reporting scope, whereas like-for-like energy use fell.

### Evidence
- SRC_132890ec7ad3 | certificates-2023.csv | All listed rows proxy sum is 37,573,009.07 kWh
- SRC_cbb06cd08102 | certificates-2025.csv | All rows proxy sum is 46,053,632.59 kWh (+22.57%), while

## 823836bf-9f47-41d5-8f07-5331ee0e3a6c

For the two records attaining the maximum Act_height of 89.0 m (Tree_code 194608 and 205204), the Location field and Site_name are entirely blank, with Tree_locn containing only relative house numbers ('21' and 'between 5/7'). We cannot place them reliably on a map from this export alone because no street name, ward, or coordinate geometry is provided.

### Evidence
- SRC_3670aa7c7878 | DLR.json | Records 194608 and 205204 have Act_height=89.0, blank
- SRC_2c9766a7c172 | Metadata | Lacking street network links or spatial geometries

## 828abd00-8f62-4644-9e4c-eae906cee74c

For MT_162 on 16 January 2012, total energy represented is 9,392.10 kWh. This is calculated by taking the sum of the 96 quarter-hour power readings (37,568.40 kW) and dividing by 4, according to the publisher's conversion rule.

### Evidence
- SRC_c895480d4a54 | date 2012-01-16, MT_162 | sum of 96 power values is 37,568.40 kW
- SRC_320634154ffe | additional_info.summary | 'To convert values in kWh values must be divided by 4'

## 82d74f9a-8a44-44ee-8e9f-c20bd3adec1d

No. Leaving the lot space around Pioneer Livery uncoloured on an 1886 fire insurance map indicates unbuilt private yard area at that date, not public right-of-way, parkland, or current pedestrian access.

### Evidence
- SRC_6bc0da1d4d44 | Analysis.md | Mapped use or uncoloured space is not legal access or

## 839480ab-e2cb-40e9-bd84-6cd484eebee9

Exactly 145 respondents (26.70% of the 543 non-users) selected 'not suitable for children to play' as their reason for not using local green spaces. Yes, all 145 would fit in a hypothetical 150-person outreach pilot.

### Evidence
- SRC_1613187ceffd | accra.html / accra.pdf, Table 3, page 9 | Reasons for not using (n=543): Not suitable for children
- SRC_1613187ceffd | Calculation | 145 <= 150 pilot capacity

## 83d428f2-313f-4787-83e2-9b6d1a57e477

The printed arithmetic is inconsistent. The paper reports that nine counties contained 79 (29%) urban areas out of the 307 national total. However, exact division of 79 by 307 yields 25.73%, separating the printed 29% claim from the true mathematical proportion of 25.73% implied by the reported counts.

### Evidence
- SRC_4a8d9f329087 | Results, pp. 11-12 | Text reports 79 (29%) of 307 urban areas; exact

## 842e0d30-d1b2-46f9-ac00-73268ad39981

Exactly 70,908 keys occur in both the register baumnummer values and the inventory stripped BK_ IDs.

### Evidence
- SRC_6d18ee871a91 | baumnummer | 70,908 shared tree identifiers
- SRC_2af3e1e5670c | baumnummer | matching stripped BK_ prefix identifiers

## 8457add5-d359-438e-b95f-4ddbec5bcfcb

The published loss percentage is 5.00%, whereas the formula 100×(purchased−sold)/purchased gives 4.97% (purchased: 11,495,868,000 kWh; sold: 10,924,657,301 kWh). Retaining the source figure gives 5.00%.

### Evidence
- SRC_2c00a653a45a | row 2009/2010, Percent loss (%) | Published: 5.00%
- SRC_2c00a653a45a | row 2009/2010 | Formula: 100*(11,495,868,000 -

## 84a433c1-06b2-4a0e-ad6b-ef618e766cfd

Calculated from their 3D surface normal vectors, both coordinate-derived roof planes have a tilt of 40.0° (39.95°) above horizontal. You cannot simply copy the stored roofpitch value: the database records roofpitch=50.0, which represents the complementary angle measured from vertical (zenith angle) rather than the angle above horizontal.

### Evidence
- SRC_022c9f4ad7d0 | nodes (BoundarySurface 9260 & 9262) | Stored roofpitch is 50.0, while 3D plane normals give
- SRC_37c01579003b | Section 3 | RoofPitch attribute conventions in CityGML 2.0 exports

## 851c36d1-e79e-4a51-953c-18d52af14a5e

No, the high-income district row does not clearly show lower odds of home greening after adjustment. While the unadjusted model showed significantly lower odds with a crude OR of 0.27 (95% CI: 0.18-0.41), the adjusted estimate attenuates to an AOR of 0.97 (95% CI: 0.63-1.50). Because the adjusted confidence interval includes 1.00, the association is statistically non-significant.

### Evidence
- SRC_1613187ceffd | Table 8, p. 14 | High-income district home greening crude OR=0.27 (95% CI:

## 85253c5b-7f85-43e1-ad73-49c3dbb06691

The spaces assigned flat label 1 (AR_Ruum.722_Eluruumi_number = "1") are 1-1, 1-2, 1-3, and 105. A room-name-prefix filter matching '1-' would miss space 105.

### Evidence
- SRC_9d189c949620 | IfcSpace, AR_Ruum.722_Eluruumi_number='1' | spaces 1-1, 1-2, 1-3, and 105

## 8532ae9f-788c-4392-8df5-bfaaaf09d393

With a footprint of 4,002.49 m², usable area is 2,401.49 m² (60%), yielding an installed capacity of 480.30 kWp (0.20 kWp/m²) and annual generation of 432,268.38 kWh (900 kWh/kWp).

### Evidence
- SRC_19befa46a111 | CG81TDJ17AXG | Footprint area 4,002.49 m2; usable 2,401.49 m2; 480.30

## 8720ea1f-8abd-498a-b47b-a82daad8ab58

A hypothetical 10% electricity cut delivers the largest annualised reduction at Civic Offices, offering a reduction of 823,124.13 kWh (from its annual proxy of 8,231,241.28 kWh, with 40,862 m² at 201.44 kWh/m²/yr). Civic Offices is not the highest-intensity building; the highest-intensity building is Markievicz Leisure Centre at 484.43 kWh/m²/yr (which offers a smaller 68,837.50 kWh reduction due to its 1,421 m² area).

### Evidence
- SRC_cbb06cd08102 | Civic Offices | 40862 m² * 201.44 kWh/m² * 0.10 = 823,124.13 kWh reduction
- SRC_cbb06cd08102 | Markievicz Leisure Centre | Electricity intensity is 484.43 kWh/m² (highest in

## 884b9cbd-a0aa-4273-800b-620f2895cbd8

For the first data record (CSV line 2), adding Heating_Energy (9,548.84 kWh) and Water_Systems_Energy (3,460.44 kWh) gives exactly 13,009.28 kWh. This is within 0.01 kWh of the reported Total_Heating_Energy of 13,009.29 kWh, reconciling the components within rounding precision.

### Evidence
- SRC_e962e3fc4df4 | line 2 | Heating_Energy=9548.84, Water_Systems_Energy=3460.44
- SRC_e962e3fc4df4 | line 2 | reported Total_Heating_Energy is 13009.29 kWh

## 8868f281-b628-4dd9-86cb-9d4c90c3d449

No. The context specifies that the supplied boundary represents the historical 2020 boundary structure, even if the dataset export/build file date was 2023.

### Evidence
- SRC_64eab3416b2b | boundary temporal scope | Municipal boundary represents 2020 delimitation

## 8902580b-6dfc-4166-a9a0-51590c7e7d57

No, the paper does not establish that residents can afford the journey or obtain needed services. The authors state under Limitations (pp. 17-18) that the study measures only geographic physical access, which does not guarantee economic affordability (fares, healthcare costs) or that destination facilities have available personnel, equipment, or essential supplies.

### Evidence
- SRC_4a8d9f329087 | Limitations, pp. 17-18 | Physical travel time does not guarantee affordability

## 891eeaf0-e4e6-47ce-9ae4-947adaac1d09

There are exactly 6,321,269 records marked as first returns (return_number = 1), representing 99.19% of all 6,373,072 point records in this tile. This is a laser pulse return statistic, not a count of physical ground objects.

### Evidence
- SRC_43a81f2c544c | return_number == 1 | exactly 6,321,269 records (99.19% of total 6,373,072)
- SRC_736da2a3bcf3 | ReadingGuide.md | return statistics describe pulse interactions, not object

## 89bdc4d2-0e98-4a9e-bc64-aa16d7519be7

DCC contains 518 distinct non-null Species labels, while DLR contains 180 distinct non-null Common_nam labels. The larger label count in DCC is not sufficient to rank the two councils' botanical biodiversity: DCC records scientific botanical binomials (differentiating cultivars, subspecies, and varieties, as well as operational categories like 'Suitable Planting Location'), whereas DLR records broad vernacular English common names (e.g. 'Oak', 'Maple'). Comparing taxonomic diversity requires standardized botanical matching.

### Evidence
- SRC_a9426f7d7b10 | DCC.json | 518 unique non-null botanical Species labels
- SRC_3670aa7c7878 | DLR.json | 180 unique non-null English Common_nam labels

## 8ae7968d-cec5-477f-87c0-df83c84cfe2b

No, it does not select the same 36th record. Full-precision sorting selects CSV line 459140 (EUI = 13.6722 kWh/m²), whereas rounding EUI to two decimals produces a tie at 13.67 kWh/m² where the line-number tie-breaker selects CSV line 351531 (full-precision EUI = 13.6744 kWh/m²). The difference occurs because pre-rounding collapses minute physical distinctions (0.0022 kWh/m²) and allows earlier line numbers to jump ahead.

### Evidence
- SRC_e962e3fc4df4 | shortlist rank 36, full precision | selects CSV line 459140 with EUI 13.672242
- SRC_e962e3fc4df4 | shortlist rank 36, rounded EUI | selects CSV line 351531 with EUI 13.674395

## 8b1ec48a-4683-4133-a2f2-8bf94bae743f

No, you cannot assume the default horizon calculation accounts for neighbouring buildings. PVGIS calculates its default horizon shading profile from the 90 m x 90 m SRTM-3 Digital Elevation Model, which captures only topographic shading from distant terrain, hills, and mountains. The report explicitly states that if local shading from surrounding buildings or near structures must be considered, the user must manually supply and input the custom horizon profile for each evaluated location.

### Evidence
- SRC_bcf6d961527d | Page 18, Section 4.3 | SRTM-3 DEM (90m resolution) calculates shadows from
- SRC_bcf6d961527d | Page 18, Section 4.3 | 'if the user needs to take into consideration surrounding

## 8be76725-66fe-4a0e-9121-96860e4a156d

No, writing 45,000 distinct crashes would be misleading. The police reports and crowdsourced records overlap significantly, and crowdsourced data contains multiple reports per unique crash event.

### Evidence
- SRC_78771532494d | excerpt pages 8-9 | Crowdsourced Twitter reports overlap with police records

## 8bf7bd6f-9118-4127-ba3c-be4948a914bd

September 2012 (month 9) had the most recorded rentals in 2012, with a monthly total of 218,573 rentals.

### Evidence
- SRC_7824dbf4af25 | day.csv | September 2012 (mnth 9, yr 1) peak monthly rentals:

## 8d0b8fd5-3660-413c-92f7-bf422c3d7907

The briefing total is 792.04 (734.04 adjusted serious plus 58 recorded fatalities). Zero serious-adjustment values on fatal rows do not mean no fatalities; fatal casualties are excluded from adjustment probabilities by design.

### Evidence
- SRC_65a39d9d2386 | casualty-2025.csv | 58 fatal casualties + 734.04 adjusted serious = 792.04
- SRC_c7df263a4ff2 | severity-guidance.txt | Fatal casualties are excluded as they are not given

## 8d75f85c-6583-401a-b04f-20548606683f

No, they changed at different rates: total residential consumption changed by -5.54% (from 26,200,821.77 MWh to 24,748,592.78 MWh), whereas use per delivery point changed by -3.98% (from 11,119.3 kWh to 10,676.2 kWh).

### Evidence
- SRC_caab194617f5 | ILE-DE-FRANCE 2022-2023 Résidentiel | Total change: -5.54%
- SRC_caab194617f5 | ILE-DE-FRANCE 2022-2023 Résidentiel | Per point change: -3.98%

## 8d950ba0-a72d-42cf-8802-b14d47ff390e

For bare-earth returns only (class 2), there are exactly 419,634 records. Their minimum elevation is 1.81 metres (5.94 US survey feet) and their maximum elevation is 9.63 metres (31.59 US survey feet), converted using exactly 1200/3937 metres per US survey foot.

### Evidence
- SRC_43a81f2c544c | classification == 2 | exactly 419,634 points; Z min is 5.94 ft (1.81 m), Z max
- SRC_736da2a3bcf3 | US survey foot conversion | exactly 1200/3937 metre per US survey foot

## 8da04745-8126-44dc-9f65-b1ffbe501415

There are 52 Metropolitan Police collisions on 30 March 2025. You cannot convert every time to UTC by subtracting one hour: collisions before the 01:00 clock change were already GMT (UTC+0); only post-change times are BST (UTC+1).

### Evidence
- SRC_e2c1af58e0f2 | collision-2025.csv | 52 Met collisions on 30/03/2025
- SRC_6ff2cf7300da | Analysis.md | Do not invent UTC offsets without establishing timezone

## 8dfeceb1-c59c-4825-bebd-c71d072dad8c

The LAZ header declares 24,049,593 point records. The header itself does not contain an embedded coordinate reference system; its assignment to EPSG:27700 comes from download provenance.

### Evidence
- SRC_f0fbee606ae6 | binary header offset 107 | 24,049,593 point records declared
- SRC_f0fbee606ae6 | Analysis.md | The LAZ header does not embed a CRS

## 90267fa9-7b1f-4c84-b5d3-37986bb3fd53

Yes, tree 00008100_0022a4bf identifies its Latin genus as Prunus in the gattung field, despite the blank gattung_deutsch label.

### Evidence
- SRC_9ca54b6f58c8 | strassenbaeume.gpkg | Tree 00008100_0022a4bf gattung is Prunus

## 917d20c9-3708-4254-b7d0-399679c22ee0

Keeping first and last returns with each record counted only once preserves exactly 6,369,670 records. Simply adding first returns (6,321,269) and last returns (6,321,209) is wrong because single-return pulses (6,272,808 records) are simultaneously both the first and last return, meaning addition double-counts them.

### Evidence
- SRC_43a81f2c544c | return_number == 1 or return_number == num | exactly 6,369,670 unique records survive
- SRC_43a81f2c544c | single returns | 6,272,808 records have number_of_returns == 1

## 91aa028e-88bf-42ff-ac8c-37b7b44f2b43

The history file (history.csv) contains exactly 811,555 measurements across 375,064 distinct RAD_TYPE/RAD_EMP_NO identifier pairs. You cannot call 811,555 a tree count; it represents the total number of historical diameter measurement events, with many trees possessing multiple repeated inspection records over time.

### Evidence
- SRC_6df6aac073d6 | total rows | 811,555 measurement observations
- SRC_6df6aac073d6 | unique ['RAD_TYPE', 'RAD_EMP_NO'] | 375,064 distinct tree location keys

## 91da2fe8-0d17-47f2-b7de-e9abf8e419a7

The date to use for the briefing is July 1886, as published by the Sanborn Map & Publishing Company for Tombstone, Cochise County, Arizona.

### Evidence
- SRC_78ae4e9d8616 | Sheet 1 | Title block: 'Tombstone, Cochise County, Arizona, July
- SRC_8a48d73d425b | SourceGuide.md | Original work published July 1886

## 9215659b-3154-43a2-9be4-9ad6c0f675b0

There are exactly 6,373,072 point records in this tile. It is completely incorrect to use that as the number of buildings; point records represent individual laser pulse photon returns reflected from terrain, vegetation, roofs, and atmosphere, rather than delineated building polygon structures.

### Evidence
- SRC_43a81f2c544c | header.point_count | 6,373,072 point records
- SRC_736da2a3bcf3 | ReadingGuide.md | 'These are classification codes, not object

## 92a82540-a8ca-427f-980b-517453b015f4

Within the inclusive study box, all 838 park records remain (0 removed) and 394 street records remain (1 removed), totaling 1,232 retained records and 1 removed.

### Evidence
- SRC_9ca54b6f58c8 | strassenbaeume.gpkg | 394 street records within box, 1 removed
- SRC_9f709e2c940e | anlagenbaeume.gpkg | 838 park records within box, 0 removed

## 9310d50e-6908-47a0-91ec-bb2cd3223b6f

Yes, it is possible. There are 359 records with Act_height=0 altogether; 95 are labelled Stump and 264 are not Stump (including 50 Suitable location, 39 Vacant tree pit, and various species).

### Evidence
- SRC_3670aa7c7878 | Act_height, Common_nam | 359 records Act_height=0; 95 Stump, 264 not Stump

## 932968c4-46a9-496e-bce8-7f3bf19ccabe

Based on the recorded properties for relation 14189463, the candidate meets the group size requirement with a recorded capacity of 20 bicycle stands (exceeding the required 12), and meets the cost requirement as fee=no (free of charge). However, it fails the weather protection requirement because it is explicitly tagged covered=no.

### Evidence
- SRC_022c9f4ad7d0 | nodes (osm:relation/14189463) | other_tags records capacity=20, fee=no, covered=no
- SRC_37c01579003b | Section 4 | Bicycle parking tags detail capacity, enclosure and fee

## 93b6b84e-860b-4431-9f28-7d22767d6cde

For the whole Accra household sample (N = 1,914), only 2.98% (57 household heads) reported using community green spaces. The 9.5% figure in the table is scoped only to the subset who had green spaces available in their neighborhood (57 of 600).

### Evidence
- SRC_1613187ceffd | accra.html / accra.pdf | Full sample N = 1,914; Green space users n = 57 (57/1914
- SRC_1613187ceffd | accra.html / accra.pdf, Table 3 | 9.5% is 57 users out of 600 households with available

## 9485d254-000a-4ec5-8325-e8f7e217cadc

For MT_162 on 25 March 2012, exactly 8 rows are zero. They are not confined to time labels from 01:00 up to 02:00; four of the eight zero readings occur between 01:00 and 01:45, and the remaining four extend across the hour from 02:00 up to 02:45.

### Evidence
- SRC_c895480d4a54 | date 2012-03-25, MT_162 | exactly 8 rows have 0.0 kW: 01:00:00 to 02:45:00 inclusive
- SRC_320634154ffe | additional_info.summary | notes describe missing spring hour zero-fill

## 94e61108-ddd9-4456-9755-0c573da75e97

Ignoring letter case, the total is 865 records, split into 451 records for 'Fairview Park' (mixed case) and 414 records for 'FAIRVIEW PARK' (all uppercase).

### Evidence
- SRC_a9426f7d7b10 | DCC.json | 451 records 'Fairview Park' and 414 records 'FAIRVIEW

## 94fee40c-16b7-419f-afdc-e8f1713ce410

No, a complete reported-area total cannot be produced without repairing source values. The valid-entry subtotal is 840.40 m² across 59 spaces, but room 23-2 has an invalid text value of "18-5" in its AR_Ruum.120_Pindala attribute, preventing a complete total.

### Evidence
- SRC_9d189c949620 | IfcSpace 2.korrus & AR_Ruum.120_Pindala | 59 valid entries total 840.40 m²; room 23-2 has invalid

## 953f38f1-f263-4aec-a6e7-38cc9885f292

Under the Poor-and-tall screening rule, qualifying records were identified, and the nonblank Street field records provide the necessary location identifiers for planning follow-up.

### Evidence
- SRC_a9426f7d7b10 | Height, Condition, Street fields | Poor-and-tall screening selection

## 95a0bbc8-35d7-48f3-91d7-66bf3044bd78

No. Note 1 states that properties over 200 m² previously split into 201–250 and Over 250 were combined from 2011 onward due to small sample sizes; only 'Over 200' is published for 2024.

### Evidence
- SRC_ca354360133e | Notes, Note 1 | 201 to 250 combined into Over 200 from 2011 onwards
- SRC_ca354360133e | Table_1, row 2024 | Recorded as [no data]

## 95e3380b-89e4-4558-ba91-095524bb6688

In UK DD/MM/YYYY format, 03/04/2025 means 3 April 2025 (64 Met collisions) and 04/03/2025 means 4 March 2025 (65 Met collisions).

### Evidence
- SRC_e2c1af58e0f2 | collision-2025.csv | 64 collisions on 03/04/2025; 65 collisions on 04/03/2025
- SRC_6ff2cf7300da | Analysis.md | Dates are interpreted day/month/year

## 9609bdcb-3de5-43bc-ba0f-a52dd0d695e5

Excluding lift links (mode 5) disconnects the route: no step-free path exists from Williams St to platform 1. This modelled failure does not establish that the real station is closed, only that step-free access in the model depends entirely on lifts.

### Evidence
- SRC_4777e72e4288 | pathways.txt | Removing mode 5 breaks all paths to platform 1
- SRC_acc30d17ad8d | ReadingGuide.txt | Excluding lifts removes mode 5; model does not prove

## 968e0e92-15e1-461d-a408-121e6adfb525

At the stated scale of 50 feet to an inch, 1.6 inches equals 80.00 feet or 24.38 metres (80 × 0.3048 m). Measuring 1.6 inches on a resized screen image does not give the same guarantee because display zoom alters physical inches.

### Evidence
- SRC_78ae4e9d8616 | Sheet 1 | Scale stated as 50 feet to an inch
- SRC_6bc0da1d4d44 | Analysis.md | Scale calculation uses 1 foot = 0.3048 m; display sizing

## 96b19d08-10d6-405c-8ff5-de30bf6d6aff

The Water Facilities note states that the Huachuca Water Co.'s Works conveys water from a reservoir (26 miles away and 780 feet above Allen Street) via 7-inch pipes to the town limits, supplying 55 fire hydrants. The City Water Works Co. pipe does not belong to this fire-service provision, as the note explicitly specifies it is 'for family use only'.

### Evidence
- SRC_78ae4e9d8616 | Sheet 1 Water Facilities Note | Huachuca Water Co.'s Works conveys water in 7" pipes to

## 97eb78f5-c53a-46de-bea9-15f7ebcc5de1

No, you cannot simply add the two areas because they spatially overlap. The naive sum of their raw >= 6 m areas is 23,406.88 m² (19,654.38 m² + 3,752.50 m²), the correct geometric union is 20,871.12 m², and the amount of double counting is exactly 2,535.75 m² (40,572 overlapping pixels).

### Evidence
- SRC_6341327af7f5 | surface.tif & SRC_d6fbb6c886a0 | Naive sum 19654.38 + 3752.50 = 23406.88 m²
- SRC_157f7bbe36d1 | StudyAreas.geojson | Union of masks covers 20871.12 m², double counting

## 983581ce-6200-466e-8b75-f9f80e440eec

Spencer St entrance 4 (vic:rail:SSS_sEN4) is closest to Southern Cross Platform 9 (stop 22188) in a straight line, at 119.62 metres (WGS84 ellipsoidal distance).

### Evidence
- SRC_9d999a4195e2 | stops.txt | vic:rail:SSS_sEN4 straight-line distance 119.62 m to stop

## 98596035-9ecf-481c-abc4-b404ca895601

No. This case contains only land-cover rasters and boundary vectors without resident population figures, so per-capita metrics cannot be derived from this case alone.

### Evidence
- SRC_64eab3416b2b | SourceGuide.txt | Population data are not supplied in this case package

## 997501b5-df7f-4ded-811c-25db89dd17f0

Pioneer Livery and the Occidental Hotel are in the same block, Block 4. The four surrounding streets are Fremont Street to the north, Allen Street to the south, 4th Street to the west, and 5th Street to the east.

### Evidence
- SRC_cd7894632d0a | Sheet 2 | Block 4 contains both Occidental Hotel and Pioneer Livery

## 99786b9c-586f-4219-b7c1-658988f021e9

No, we cannot promise a wheelchair-accessible bus from these files. Neither trips.txt nor stops.txt contains wheelchair accessibility fields (wheelchair_accessible or wheelchair_boarding), leaving accessibility unstated.

### Evidence
- SRC_625739440a7f | stops.txt | Accessibility columns omitted from archive

## 99ca2ec3-9369-4cc9-9fd7-24b5dcb0263e

There are 518 distinct non-null Species labels, and 152 rows have no label (null/blank). No, the distinct label count is not a count of biological species because labels include administrative categories and spelling variants.

### Evidence
- SRC_a9426f7d7b10 | Species column | 518 distinct non-null labels, 152 null/blank rows

## 9a1a2f89-cc16-4d4b-9c7b-57bc40c3389b

Exactly 3,752.50 m² of raw height differences >= 6 m falls within the Inspection corridor. However, this raster statistic alone is not enough to tell a bus operator that the route is obstructed: DSM−DTM values represent elevated objects such as overhead bridge structures, street lighting columns, utility wires, and adjacent building canopies rather than physical vehicular blockages on the road carriageway.

### Evidence
- SRC_6341327af7f5 | surface.tif & SRC_d6fbb6c886a0 | 60,040 cells in Inspection corridor have DSM-DTM >= 6m
- SRC_4d4d5999b8ba | Analysis definitions | Surface raster heights measure elevated overhead objects

## 9a2e8722-f2f3-477d-ac3d-ad207032b261

For space 3-1, the standard Pset_SpaceCommon.Category is 'Residential and Recreation' and the custom AR_Ruum.115_Kategooria is 'elutuba/köök' (living room/kitchen). No, an importer should not merge them as identical values because they represent different classification granularities: high-level usage category versus specific room function.

### Evidence
- SRC_9d189c949620 | IfcSpace 3-1, Pset_SpaceCommon & AR_Ruum | Category='Residential and Recreation'

## 9a369e5e-aaa3-422c-85a5-5b45d3012909

Calculated directly from the 3D polygon ring coordinates of building BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf, the two LoD2 roof planes measure 74.36 m² each (74.3575 m² and 74.3582 m²), giving a total 3D sloping roof surface area of exactly 148.7 m².

### Evidence
- SRC_022c9f4ad7d0 | nodes (GeometryRing 48706 & 48708) | 3D cross product of exterior rings yields 74.36 m² per
- SRC_cf3491f58108 | Coverage | Coordinates in EPSG:3879 with metre z define exact LoD2

## 9b9f36d6-51bc-4a56-bc64-d3510a82df7f

The historical revisions CSV contains exactly 824 change rows across 127 distinct collision IDs (accident_index). Neither number should be added to the 2025 collision total: they represent historical retroactive corrections to records from earlier reporting years (1995 to 2007), not newly occurring or additional collisions in 2025.

### Evidence
- SRC_19af4c6b9290 | Historical revisions CSV | 824 rows across 127 unique accident_index values
- SRC_6ff2cf7300da | Analysis | Historical revision rows reflect retrospective

## 9c31aaef-bf3c-46e3-b77f-b9fd8b88ff36

The highest energy sold occurred in 2007/2008, with a total of 11,163.19 GWh (11,163,186,073 kWh).

### Evidence
- SRC_2c00a653a45a | row 2007/2008, Energy (kWh) sold | Peak value: 11,163,186,073 kWh (11,163.19 GWh)

## 9c6c053b-075a-4f49-ae45-eda77edb0423

For worksheet row 2, X4 is 21.43% of X2 (110.25 / 514.50 = 21.43%). The sum X3 + X4 (294.00 + 110.25 = 404.25) is exactly 110.25 below X2 (514.50 − 404.25 = 110.25), which equals another roof/floor area component.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, row 2 | X2=514.5, X3=294.0, X4=110.25; X4/X2=21.43%; X2 - (X3+X4)

## 9d24effd-5648-43b0-8ac9-cf3e70b2b0af

DLR has exactly 451 entries with Age code 0, while DCC has 617 entries carrying the explicit 'Newly Planted (Within 5 years)' label. We cannot count them as the same age group: DLR's Age code 0 is an internal coding value that may denote unrecorded age or a distinct nursery classification, whereas DCC's label specifically defines an age threshold up to 5 years. Without an explicit data dictionary crosswalk establishing equivalence, merging them into one age cohort is unwarranted.

### Evidence
- SRC_3670aa7c7878 | DLR.json | 451 records have Age==0
- SRC_a9426f7d7b10 | DCC.json | 617 records carry explicit 'Newly Planted (Within 5

## 9d7d21f4-f480-4335-a3ec-4b48d26e390e

For Boxing Day (Saturday 26 December 2026), 1,992 scheduled trip IDs are active after applying calendar exceptions. Ignoring exceptions and using raw Saturday flags yields 3,984 trips.

### Evidence
- SRC_dd4d119167a0 | calendar.txt | Saturday baseline yields 3984 trip IDs
- SRC_a499bf6a5ce6 | calendar_dates.txt | Exceptions resolve active count to 1992 trips

## 9e697cb0-cace-4829-b87d-542a67a77dcf

In 2024, 25,966 trees were planted and 184 were removed, resulting in a net addition of 25,782 trees.

### Evidence
- SRC_6eef62cb8980 | row annee=2024 | Planted: 25,966, Removed: 184, Net: 25,782

## 9ee9edec-5d11-4273-be24-1beda194895a

The electricity sample is larger by 4,542,606 dwellings in 2024 (23,484,625 vs 18,942,019). This difference does not reflect off-gas homes alone because administrative matching filters also exclude valid records.

### Evidence
- SRC_ca354360133e | Table_2a and Table_1a, row 2024 | Electricity: 23,484,625, Gas: 18,942,019 (diff =
- SRC_ca354360133e | Cover sheet, Methodology | Matching and filtering exclusions prevent equating sample

## a1058c3d-3747-4ccb-b196-c8de3f3419b1

No, it would not be fair to claim real-world canopy growth; ESA WorldCover changed its classification algorithm between v100 and v200, which dominates annual label differences rather than actual physical land cover change.

### Evidence
- SRC_c0bd49744fb1 | Section 1 | Different algorithms used for v100 and v200; label

## a106b266-075d-4e01-a9f0-9565d5c81f99

Measuring the roof faces from above on the horizontal plan gives a combined 2D plan area of exactly 114.0 m² (57.0 m² each). This top-down measurement understates their combined sloping surface area (148.7 m²) by 34.7 m², or 23.3% in percentage terms (a 30.5% shortfall relative to the plan area).

### Evidence
- SRC_022c9f4ad7d0 | nodes (GeometryPolygon 26451 & 26453) | Projected 2D horizontal shoelace area is 57.00 m² per
- SRC_022c9f4ad7d0 | nodes | Difference (148.72 - 114.00) / 148.72 gives 23.3%

## a19321b2-0f6a-427a-99cd-83f2b4da5554

The original Readme labels season 1 as spring, whereas the UCI catalogue documentation labels season 1 as winter (1: winter, 2: spring, 3: summer, 4: fall).

### Evidence
- SRC_7824dbf4af25 | day.csv | Season 1 corresponds to Jan-Mar; Readme calls it spring

## a2173b58-9992-4aeb-ac54-c0550ac0a2fe

WD-6294 has the largest planar area at 139.83 m² (compared to 73.93 m² for WO-5718 and 41.64 m² for SE-5521).

### Evidence
- SRC_abecc73b3d4f | baumnummer=WD-6294 | planar crown footprint area 139.83 m²
- SRC_abecc73b3d4f | baumnummer=WO-5718 & SE-5521 | planar areas 73.93 m² and 41.64 m²

## a3497c6c-d9e2-42d2-a73f-3c5585b6da8b

Injury-based reporting (IBRS) was used in 41.78% of Thames Valley records (1,548 / 3,705) and 37.92% of Hampshire records (1,632 / 4,304). Hampshire has greater reporting-system uncertainty because a lower proportion used IBRS.

### Evidence
- SRC_65a39d9d2386 | casualty-2025.csv | IBRS share 41.78% in Thames Valley vs 37.92% in Hampshire
- SRC_c7df263a4ff2 | severity-guidance.txt | Greater uncertainty applies where larger proportion

## a34b2f74-b1d5-49a2-8bfc-ede125cbc45f

Hour 5 is absent on 2011-01-02. Mean over recorded hours is 0.363478, while dividing by 24 gives 0.348333. The recorded hours mean (0.363478) matches the daily temp exactly.

### Evidence
- SRC_9653e8986c3b | hour.csv | 2011-01-02 absent hour 5; 23-hour mean is 0.363478
- SRC_7824dbf4af25 | day.csv | temp value 0.363478 matches the 23 recorded hours average

## a40b495c-d7c6-4594-a4e0-961bc5003541

There are 185 records marked Dead and 17 marked Stump in the Condition field.

### Evidence
- SRC_a9426f7d7b10 | DCC.json | Condition field contains 185 Dead and 17 Stump records

## a56ab945-6a82-4c3a-af50-da8b31cee26a

According to the publisher metadata, on the October autumn time-change day (a 25-hour day), the four quarter-hour values between 1:00 am and 2:00 am aggregate (sum) the electricity consumption of two hours. You cannot recover two separate observed hourly profiles simply by duplicating the supplied rows, because the physical observations are already irreversibly summed into single aggregated values.

### Evidence
- SRC_320634154ffe | additional_info.summary | 'values between 1:00 am and 2:00 am aggregate the
- SRC_c895480d4a54 | date 2012-10-28, rows 01:00 to 02:00 | records contain aggregated 2-hour totals

## a5cef3fb-b4bd-4ee4-bfab-9859550b236a

The gap lies to the south, requiring the adjacent southern 3-by-3-degree tile (S30E030 / S33E030 grid) to cover southern Durban.

### Evidence
- SRC_64eab3416b2b | bounding coordinates | Northern tile truncates at southern municipal extent

## a672a8a9-5985-4aa4-9998-5f6c5872fb25

No. 'Measured canopy area' implies high-resolution LiDAR or aerial canopy delineation. A proper label is 'Mapped Tree Cover Area (10m pixel classification)'.

### Evidence
- SRC_64eab3416b2b | Attribution.txt | 10m satellite classification rather than true

## a70e1b34-08a7-4963-9ca2-3377924bd9da

For trees whose Species starts with 'Acer ', there are 3,648 records in total, of which 259 are marked Poor, giving a Poor percentage of 7.10% within that group.

### Evidence
- SRC_a9426f7d7b10 | DCC.json | 3,648 Acer records, 259 Poor (259/3,648 = 7.10%)

## a7b050e8-3e29-42ef-9cae-5211b91d5941

Collins St entrance 1 (vic:rail:SSS_cEN1) wins the fastest modelled route without stairs to platform 9, taking 180 seconds (3.0 minutes).

### Evidence
- SRC_4777e72e4288 | pathways.txt | vic:rail:SSS_cEN1 has shortest step-free path of 180 s to

## a7e846be-4821-4b7a-bf39-d1a522718c47

No, this is not a 2025 survey (2025 is the journal publication date). Fieldwork was actually conducted between 1 January 2022 and 30 June 2022 (January–June 2022).

### Evidence
- SRC_c0d5c6198792 | burgos.html / burgos.pdf, Section 2.3 | Fieldwork conducted between January and June 2022
- SRC_c0d5c6198792 | burgos.html / burgos.pdf, citation | Article published in PLOS ONE in April 2025

## a917ea1a-73fa-401d-af5f-dd78aa498f2b

Zero configurations violate the numerical identity X2 = X3 + 2 × X4; all 768 rows satisfy the identity exactly.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, columns B, C, D | 0 configurations violate X2 = X3 + 2*X4 across all 768

## a93c1a07-9f7d-4c61-b4e3-1c68420b953e

No. The report explicitly states that the outdated NSRDB dataset has been removed and taken offline in PVGIS 5.3.

### Evidence
- SRC_bcf6d961527d | Table 2, page 15 | NREL NSRDB removed
- SRC_bcf6d961527d | Section 2.2, page 9 | NSRDB datasets taken offline

## a964c39a-7142-40e8-9064-a6a6f4353fad

No, the circles do not overlap. With recorded diameters 3.5 m (radius 1.75 m) and 6.0 m (radius 3.0 m) and centre distance 6.72 m, the gap between nearest edges is 1.97 m.

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | Park tree 00229d31 radius 1.75 m
- SRC_9ca54b6f58c8 | strassenbaeume.gpkg | Street tree 0015058f radius 3.0 m, separation 6.72 m

## a9aa8b52-0d5c-4d48-be42-3e1077a1707b

No, calling Braille and audio information non-critical does not mean they are unimportant or optional; both are mandated by regulations and deemed essential for individuals with visual or hearing impairments. The authors classified them as non-critical specifically based on focus groups of users with physical disabilities, reflecting whether their absence strictly prevents physical bus access.

### Evidence
- SRC_4007ccef1d66 | Methods, p. 7 | Non-critical items are mandated by regulations and

## aa54d895-d321-4366-9da7-fe6e2cd5253f

Over 2024 as a whole, the climate-corrected total (232,846.00 GWh) represents 103.51% of raw GRDF consumption (224,951.00 GWh).

### Evidence
- SRC_caab194617f5 | 2024 annual totals | Corrected/Raw ratio: 232,846 GWh / 224,951 GWh = 103.51%

## aa6b4cf0-c857-411d-8ec6-071038a94580

The latest end date in calendar.txt is 20261231 (31 December 2026). This does not mean every route runs continuously up to that date, as each service operates under specific day-of-week flags, date intervals, and exception entries.

### Evidence
- SRC_dd4d119167a0 | calendar.txt | Latest end_date is 20261231; services operate on specific

## ab07606c-d3df-459f-923c-68d87fce8ad4

For X5 = 3.5, mean Y1 is 13.34 based on 384 samples. For X5 = 7.0, mean Y1 is 31.28 based on 384 samples.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, columns E & I | X5=3.5: mean Y1=13.34 (n=384); X5=7.0: mean Y1=31.28

## ab426c4d-94cd-439b-ad31-e633554ba83d

Exactly 876 history measurements have a DHP value at or below zero (≤ 0). This does not indicate the number of dead trees; zero or negative values represent field data-entry errors, felled/stump placeholder codes, or unmeasured young plantings, rather than an audited mortality count.

### Evidence
- SRC_6df6aac073d6 | RAD_DHP column | exactly 876 records have RAD_DHP <= 0
- SRC_38ac8a9325e9 | metadata | DHP is trunk diameter; non-positive values reflect

## ab52bffb-924d-4c5c-b78a-f3a4c88b2a15

Across both pages, exactly 4 distinct buildings were downloaded: NL.IMBAG.Pand.0503100000004561, 0503100000004562, 0503100000004563, and 0503100000004567. The page counters disagree with the total because Page A returns 2 features and Page B returns 3 features, with building 0503100000004563 duplicated across both pages.

### Evidence
- SRC_535ab8cab643 | 3dbag_page_a.json & 3dbag_page_b.json | 4 distinct building identifiers across both pages (4561

## ab945b47-cee4-4ce7-bcca-01441e27bf08

Energy sold grew by 0.76% in 2018/2019 relative to 2017/2018 (increasing from 10,238.62 GWh to 10,316.74 GWh, stored as 0.00763).

### Evidence
- SRC_2c00a653a45a | row 2018/2019, Percent energy growth (%) | Growth: 0.76% (+78,119,034 kWh)

## ac0f2f90-327a-4406-9e4f-f0e922bf6a88

It should say that 35% of road deaths occurred within 20 meters of a matatu stop (not that stops caused crashes). The distance is 20 meters. No, this spatial correlation tells us nothing causal; stops are natural pedestrian activity hubs.

### Evidence
- SRC_78771532494d | Page 13 (printed 11) | 35% of deaths within 20m of matatu stop; spatial

## ac12f62b-444e-4c84-ac63-966014eed484

No, ticket prices cannot be calculated from this snapshot alone. The feed contains no fare tables (fare_attributes.txt/fare_rules.txt); agency_fare_url is an external web link, not a machine-readable fare amount or pricing matrix.

### Evidence
- SRC_179f38e05b94 | agency.txt | agency_fare_url provides external hyperlink without

## ac280272-800e-4ac7-bf7c-53acac799f71

No. The actual recorded maximum Z is 661.57 m, which represents elevation above the ordnance datum (sea level), not building height above ground.

### Evidence
- SRC_f0fbee606ae6 | header bounding box | Max Z = 661.57 m above ordnance datum
- SRC_f0fbee606ae6 | Analysis.md | Distinguish point Z from surface-minus-terrain height

## acd38301-3366-4e8a-974c-78664fe9ab11

No, they are blank/empty cells (unrecorded data), not reported as zero. The reported loss percentage for 1978/1979 is 0.05 (5.00%).

### Evidence
- SRC_2c00a653a45a | row 2 | columns I & J are blank (null); column H Percent loss is

## ace4ca34-a7a4-4f1c-bc5c-4ad26ee74876

Tell someone meeting the train: calendar date Sunday 8 November 2026, local clock time 03:49 (3:49 AM). In GTFS, 27:49 extends the Saturday service day into 03:49 the next morning.

### Evidence
- SRC_d06cdc5bef2e | stop_times.txt | Destination arrival 27:49 on service day 2026-11-07
- SRC_acc30d17ad8d | ReadingGuide.txt | Hours beyond 24 extend the same service day

## adb69e30-5504-492f-a302-4a08df8a09df

The supplied detailed LoD 2.2 mesh contains 85.1 m² (85.13 m²) of 3D roof surface. It does not agree with adding the published roof attributes; the published flat roof area is 0.3 m² (b3_opp_dak_plat) and sloping roof area is 90.54 m² (b3_opp_dak_schuin), summing to 90.84 m² (5.7 m² larger than the mesh due to overhang generalizations).

### Evidence
- SRC_535ab8cab643 | CityObjects NL.IMBAG.Pand.0503100000004563 | Mesh 3D roof area is 85.1 m²; does not agree with

## adf804e8-7dd4-420c-9853-c4e2e5cda127

The historical guidance gives two crucial cautions: First, vehicle_type 9 for cars was only introduced in the 2005 specification; prior to 2005, code 109 was used, so filtering solely on vehicle_type 9 excludes all pre-2005 cars from long time series. Second, under the 2005 specification, coordinates were only recorded to 5 figures (10 m accuracy) with a trailing zero added to mimic 6 figures, which align along artificial grid lines rather than road centerlines; true 6-figure coordinates (1 m accuracy) were only fully adopted by the final police forces in 2018.

### Evidence
- SRC_cd8e4f0d2a47 | Understanding historical data | Cars coded as 109 prior to 2005 specification before
- SRC_cd8e4f0d2a47 | Section on Coordinates | 2005 spec recorded 5 figures with padded trailing zeros

## ae027518-96d1-4db0-b370-6ace78f4a9bf

Exactly 33 records have no planting year (pflanzjahr null or 0), and exactly 33 records have no stored age (standalter null or 0) across all 1,233 records.

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | 33 park records lack planting year and age
- SRC_9ca54b6f58c8 | strassenbaeume.gpkg | All 395 street records have planting year and age

## ae16906e-b1f8-4666-8db5-820c2b9da738

Under the weekday time windows (Mon-Fri 08:00-09:00 or 15:00-16:00), 225 West Midlands under-16 casualties fall in those windows, involving 208 separate collisions.

### Evidence
- SRC_65a39d9d2386 | casualty-2025.csv | 225 under-16 weekday-window casualties across 208
- SRC_6ff2cf7300da | Analysis.md | Child time-window: ages 0-15, Mon-Fri 08:00-09:00 or

## ae2a9995-6f36-4665-9521-c93c16d40738

WD-6294's crown footprint is 98.19 m² larger than SE-5521's (139.831741 m² − 41.641962 m² = 98.189779 m², rounded to 98.19 m²).

### Evidence
- SRC_abecc73b3d4f | baumnummer=WD-6294 & SE-5521 | unrounded areas 139.831741 m² and 41.641962 m² (diff:

## ae2da702-68ba-4da6-a42c-fa7bdf21b447

Metropolitan Police vehicle records are explicitly flagged as e-scooters (escooter_flag=1), belonging to 246 distinct collisions.

### Evidence
- SRC_a1c476447c98 | vehicle-2025.csv | 247 Met vehicle records with escooter_flag=1 across 246

## ae4e61f8-cbce-49f3-a3ea-c2670203d989

No, having 96 rows does not prove that both days represented 24 physical hours with a uniform one-to-one mapping. On 25 March 2012, only 23 physical hours elapsed (with 4 synthetic zero-fill rows inserted for the missing clock shift hour), whereas on 28 October 2012, 25 physical hours elapsed (with 4 rows aggregating two physical hours each).

### Evidence
- SRC_320634154ffe | additional_info.summary | all days present 96 measures despite 23-hour March and
- SRC_c895480d4a54 | timestamps 2012-03-25 and 2012-10-28 | both dates formatted with exactly 96 rows

## ae4f7601-aa23-42c6-b6d2-0aa0d3c58504

Filtering to casualty_type 23 selects 481 rows across GB. The supplied codebook does not justify calling this an e-scooter total: code 23 is defined as 'Electric motorcycle rider or passenger' and 'Personal Powered Transporter', not exclusively e-scooters.

### Evidence
- SRC_65a39d9d2386 | casualty-2025.csv | 481 GB casualties with casualty_type=23
- SRC_f52a2b9b119f | data-guide-2025.xlsx | Code 23 defined as Electric motorcycle / Personal Powered

## aece4244-b798-4f63-8d1c-d7b0a12681f9

Three buildings satisfy all three conditions: X1MQXNXA5C4P (585.45 m², 3 addresses, 2 parcels), CG81TDJ17AXG (4002.49 m², 8 addresses, 4 parcels), and 46JPDFD7KW3E (987.18 m², 2 addresses, 2 parcels).

### Evidence
- SRC_19befa46a111 | Buildings.geojson | Projected EPSG:2154 footprint areas > 500 m2
- SRC_73c107c36dd2 | BuildingDetails.json | Address and parcel counts >= 2 for X1MQXNXA5C4P

## af51e25c-8fc2-4a59-9523-269ce38400ec

No, tree locations have not been lost. While the legacy internal attribute column geometrie_gdo is empty (null for all 81,142 records), the true spatial locations are fully preserved and valid in the GeoJSON geometry property (as WGS84 Point features).

### Evidence
- SRC_6d18ee871a91 | geometrie_gdo & geometry | geometrie_gdo is null but GeoJSON geometry contains valid

## afeeafa0-72b7-491e-85df-697c8eac97c7

The closest marker to CG81TDJ17AXG is 1ZCBVGT8J9B2, at a straight-line EPSG:2154 distance of 244.70 metres.

### Evidence
- SRC_c49f7085fa41 | point | Straight-line distance between CG81TDJ17AXG and

## b087f245-515f-40f9-97d6-c93cb4384426

stammumfg is trunk circumference in centimetres. Its value in metres is 1.00 m (100 cm = 1.00 m).

### Evidence
- SRC_bcdbe3f3adae | anlagenbaeume.schema.xsd | stammumfg definition: trunk circumference in cm
- SRC_9f709e2c940e | anlagenbaeume.gpkg | stammumfg value 100

## b0c7ef9d-c362-494f-80f8-f7e1a31c6e31

The exact ground area represented by one pixel is 0.0625 m² (0.25 m × 0.25 m, or 625 cm²).

### Evidence
- SRC_f0fbee606ae6 | publisher_metadata.json | 25 cm (0.25 m) grid resolution
- SRC_f0fbee606ae6 | surface.tif / terrain.tif | Cell dimensions: 0.25 m x 0.25 m = 0.0625 m²

## b2a95fd3-e76f-41e9-9eb8-552cc40eb3d6

Dropping zero-traversal links would remove exactly 1 source link (vic:rail:PKM_EN2_vic:rail:PKM_EN3_walkway_1). Under the study rule it should not be dropped ('Routing uses recorded traversal times, including zero'). Zero values represent modelling conventions, not physical teleportation.

### Evidence
- SRC_4777e72e4288 | pathways.txt | Exactly 1 pathway record has traversal_time 0
- SRC_acc30d17ad8d | ReadingGuide.txt | Routing uses recorded traversal seconds including zero

## b31a0aa5-d8f8-4795-a905-f75bf73f9615

For each compactness value X1, exactly 1 unique X2 value is represented across all 12 building shapes. No, this table does not let us vary compactness while keeping X2 fixed, because X1 and X2 are in a strict one-to-one deterministic relationship.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, columns A & B | each of the 12 X1 values maps to exactly one unique X2

## b31d5ecd-0b4d-415b-8944-357f660cc6b3

Of that under-16 weekday-window group, 155 were pedestrians, representing 68.89% (155 / 225). It is inaccurate to describe them all as walking to/from school: STATS19 does not record trip purpose.

### Evidence
- SRC_65a39d9d2386 | casualty-2025.csv | 155 pedestrian casualties (casualty_class=3) among 225
- SRC_6ff2cf7300da | Analysis.md | Time window is not a verified school-journey population

## b32503dd-7eca-49b9-b530-bd6094570ea0

No. This extract cannot estimate a complete city-wide tree count. It covers only a frozen 1 km² bounding box window of street trees and part of the park inventory, excluding forests and private lands.

### Evidence
- SRC_19438b79f2d9 | SourceGuide.txt | Selected window is not city-wide coverage and excludes
- SRC_154de5e9512c | publisher_csw.xml | Service scope covers street trees and municipal park trees

## b3951964-e40a-43f5-a64b-003da56af129

Among register entries for Uni Irchel with known planting year, 30.95% were planted in 2000 or later, with a numerator of 629 and a denominator of 2,032.

### Evidence
- SRC_6d18ee871a91 | strasse & pflanzjahr | 629 records planted >= 2000 out of 2,032 known-year

## b4bd486a-4813-43d8-a17a-c07ad0ca9757

There are 0 missing cells in the A2:J769 data table. No, the empty rows below row 769 or unused columns K:L should not be counted as missing observations; they are unpopulated spreadsheet canvas outside the 768-sample dataset extent.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, range A2:J769 | 0 empty cells in 7,680 data cells
- SRC_584fe4da9221 | has_missing_values | has_missing_values is 'no'

## b5196d31-f17e-4555-9098-0bd7b069c6b9

No, publication in November 2021 does not mean it was a November survey. The source project metadata records the actual aerial lidar acquisition window as 1 April 2021 to 15 April 2021 (begdate 20210401 to enddate 20210415), conducted during spring leaf-off conditions.

### Evidence
- SRC_ba4d4f7707e8 | begdate and enddate | 20210401 to 20210415 (April 1 to April 15, 2021)
- SRC_736da2a3bcf3 | ReadingGuide.md | 'Project acquisition dates, publication dates, source CRS

## b6131c7d-8c03-4558-97cc-e2a168e07f69

The declared 5.korrus level is 13.40 metres above 1.korrus (13,400 mm elevation vs 0 mm).

### Evidence
- SRC_9d189c949620 | #7340 (1.korrus: 0.) & #279276 (5.korrus: | Elevation difference: 13.40 m

## b6d99ebd-f8ad-4de6-b6ff-2bae433c1c64

shapes.txt contains 1,037,143 coordinate records across 1,700 distinct shape IDs. These coordinate records trace vehicle alignment trajectories, not additional station locations.

### Evidence
- SRC_d7a61e0acc5f | shapes.txt | 1037143 points across 1700 shapes tracing vehicle
- SRC_acc30d17ad8d | ReadingGuide.txt | Shape points describe vehicle alignments

## b7a5258c-89bc-4de3-8e19-5537a73b5ee9

In 2025, Coolock Swimming Pool has a heating intensity of 1,092.73 kWh/m²/yr and an annualised heating proxy of 854,514.86 kWh (782 m²), whereas Civic Offices has a heating intensity of 83.13 kWh/m²/yr and an annualised heating proxy of 3,396,858.06 kWh (40,862 m²). Civic Offices has the substantially larger annual heating proxy (nearly four times larger), because its massive floor area far outweighs its lower intensity.

### Evidence
- SRC_cbb06cd08102 | Coolock Swimming Pool | Heating intensity 1092.73 kWh/m² * 782 m² = 854,514.86 kWh
- SRC_cbb06cd08102 | Civic Offices | Heating intensity 83.13 kWh/m² * 40862 m² = 3,396,858.06

## b7a8ef8c-d345-4244-a4ec-52efaa54875c

Exactly 2,231 OsmRoad node records in this extract are tagged with highway=street_lamp.

### Evidence
- SRC_022c9f4ad7d0 | nodes | SELECT COUNT(*) FROM nodes WHERE labels_json LIKE
- SRC_fe6123dfaea6 | Attribution | Road node snapshot records municipal street furniture in

## b8a01e53-6f3e-44ad-a93b-2a4d2cc118ac

In 2024, detached gas mean was 16,615.5 kWh in Scotland and 15,295.8 kWh in England and Wales. Scotland’s mean was 8.63% higher (+1,319.6 kWh) than England and Wales.

### Evidence
- SRC_ca354360133e | Scotland Table_3b and EW Table_5b | Scotland: 16,615.5 kWh, EW: 15,295.8 kWh
- SRC_ca354360133e | Cross-workbook calculation | Difference: +1,319.64 kWh (+8.63% higher in Scotland)

## b97306eb-848e-4d28-8ead-6160374d8654

The step-free route takes 330 seconds, so adding a 30-second buffer requires a total time budget of 360 seconds (6 minutes). For an 08:57:30 departure, the latest start at the Williams St entrance is 08:51:30.

### Evidence
- SRC_4777e72e4288 | pathways.txt | Step-free traversal time from FGS_EN1 to platform 1 is

## b9f0f184-8568-4b98-96f7-ae0bb4133841

Under the Poor-and-tall screening rule, exactly 173 records qualify. All 173 of those qualifying records have nonblank Street text for follow-up planning.

### Evidence
- SRC_a9426f7d7b10 | DCC.json | 173 Poor-and-tall records; 173 have nonblank Street values
- SRC_36c9e32d5795 | Analysis.md | Poor condition and height in 15-20m, 20-25m, or Over 25m

## b9fe0353-11c1-47a9-a134-234665887141

No. A close geometric footprint does not authorise altering or replacing raw source values. Per competition rules and modeling conventions, invalid source values must remain invalid and not be silently repaired or presented as authentic corrected source data.

### Evidence
- SRC_9d189c949620 | IfcSpace 23-2, AR_Ruum.120_Pindala | raw label '18-5' must be preserved as invalid
- SRC_cac67f78bb13 | SourceGuide.txt | preserve original published bytes without unapproved data

## bacc0272-b174-4cc6-ad62-08abaa7fda46

For January 2024, GRDF reports raw network consumption of 40,429.00 GWh and climate-corrected consumption of 40,524.00 GWh. The climate adjustment is +95.00 GWh, which is 0.23% of the raw figure.

### Evidence
- SRC_caab194617f5 | row mois_annee=2024-01-01 | Raw: 40,429.00 GWh, Corrected: 40,524.00 GWh
- SRC_caab194617f5 | row mois_annee=2024-01-01 | Adjustment: +95.00 GWh (+0.23%)

## bb5eeaf3-55f9-4b62-b936-75e6a5038536

On 16 January 2012, baseline consumption is 854.14 kWh for MT_125 (8% saving = 68.33 kWh, cost €4,000), 9,392.10 kWh for MT_162 (10% saving = 939.21 kWh, cost €5,000), and 18,683.09 kWh for MT_200 (6% saving = 1,120.99 kWh, cost €6,000). Under the €9,000 budget, selecting the subset {MT_200} alone achieves the maximum stated energy saving of 1,120.99 kWh at a cost of €6,000, outperforming the combined subset {MT_125, MT_162} which yields 1,007.54 kWh at €9,000.

### Evidence
- SRC_c895480d4a54 | date 2012-01-16 | MT_125: 854.14 kWh; MT_162: 9,392.10 kWh; MT_200:
- SRC_320634154ffe | additional_info.summary | conversion from 15-min kW to kWh requires dividing by 4

## bc3e5a83-1ea9-47b2-991e-bcc8f35baec7

The index sends us to Sheet 1 for Tombstone Gas Works, Sheet 2 for Pioneer Livery, and Sheet 3 for City Hall. Across the two supplied detail sheets (1 and 2), we can inspect Tombstone Gas Works and Pioneer Livery, but not City Hall.

### Evidence
- SRC_78ae4e9d8616 | Sheet 1 Index | Tombstone Gas Works: Sheet 1; Pioneer Livery: Sheet 2

## bc6e84f3-a200-4941-ac1c-dbe9ed99f502

The actual 2024 gas sample total is 18,942,019 dwellings. Summing every column double-counts the individual categories because 'All houses' (16,492,207) and 'All flats' (2,449,812) are already subtotals summing to the total.

### Evidence
- SRC_ca354360133e | Table_5a, row 2024, All dwellings | Total: 18,942,019 dwellings
- SRC_ca354360133e | Table_5a, row 2024 | All houses (16,492,207) + All flats (2,449,812) =

## bd0240c9-3ad6-43ff-9f1a-4c7002ef6984

No, 20 is not the corridor's recorded area. In the requirements workbook, 20 is merely an illustrative template example value in sheet AR_Ruum. The exported IFC model (1807_EP_AR_v18.ifc) is the authoritative source for actual room inventory data, recording an area label of 63,8 (and modelled footprint of 63.84 m²) for corridor 119.

### Evidence
- SRC_2b362a842800 | Lisa-1-UBN sheet AR_Ruum, row 12 | example value 20 in template
- SRC_9d189c949620 | IfcSpace 119, AR_Ruum.120_Pindala | recorded area label '63,8' (footprint 63.84 m²)

## bdc783c6-9203-4428-ba01-614ebe7c1070

In exactly 100 supplied configurations, tabulated Y1 is larger than Y2, representing 13.02% of the 768 configurations in the sample table.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, columns I & J | Y1 > Y2 in 100 out of 768 configurations (13.02%)

## be0c72a6-b65e-4aec-a8ff-9b5ef952b983

kategorie gives 23,264 Strassenbaum rows, while status gives 23,257 Strassenbaum rows. The difference of 7 rows occurs because status classifies 7 records separately as Strassenbaum (A).

### Evidence
- SRC_6d18ee871a91 | register.geojson | kategorie: 23,264 Strassenbaum; status: 23,257

## be1abd2b-7e8a-4f34-8381-76c377303cd5

In EPSG:2154, the marker-to-marker distance between CG81TDJ17AXG and F4MYKX9KMHRT is 360.38 metres, and the shortest gap between their geometries is 242.06 metres.

### Evidence
- SRC_c49f7085fa41 | point | Marker distance between CG81TDJ17AXG and F4MYKX9KMHRT is
- SRC_19befa46a111 | shape | Shortest polygon boundary distance is 242.06 m in

## be4f604e-7c6a-44d9-ab57-cfe0c00a2139

There are 22 buildings listed in 2022, 22 in 2023, and 42 in 2025; exactly 22 buildings appear across all three snapshots. We cannot call the extra 20 entries in 2025 newly built council properties: they are existing municipal facilities (such as established fire stations and local libraries) that were newly incorporated into the public DEC monitoring and disclosure scheme.

### Evidence
- SRC_7001d790487c | certificates-2022.csv | 22 records
- SRC_cbb06cd08102 | certificates-2025.csv | 42 records, with 22 common buildings present across all

## be6ebdd8-6ead-40ef-a2de-415c6f01b082

The fare cannot be determined from these files. The absence of fare tables (fare_attributes.txt / fare_rules.txt) in the GTFS archive does not mean the journey is free; GTFS feeds routinely omit optional fare structures.

### Evidence
- SRC_625739440a7f | archive root | Fare attributes omitted; fares unpriced in feed

## befcb93c-26b2-4cb2-8604-9507f2a926ec

No. The tables cannot be joined on instant: in day.csv instant 2 is the second calendar date (2011-01-02), whereas in hour.csv instant 2 is hour 1 of the first date (2011-01-01).

### Evidence
- SRC_7824dbf4af25 | day.csv | instant 2 is date 2011-01-02
- SRC_9653e8986c3b | hour.csv | instant 2 is 2011-01-01 hour 1; keys cannot be joined

## bf42399c-4af5-4083-ab2a-ea48d71b9925

From Terminal One at 07:12, take Route N50 departing at 07:30, which arrives at Nilai Sentral at 08:15. Under the 8-minute transfer rule (earliest departure 08:23), transfer to Route N57 departing Nilai Sentral at 08:25 (a 10-minute transfer buffer), which arrives at KLIA2 at 08:45.

### Evidence
- SRC_625739440a7f | trips.txt | N50 trip R1705007_T4 departs T1 07:30 arrives NS 08:15

## bf4885d2-a29b-44d3-841f-c0b69a775fc2

The OSM object is shared, not an exclusive match (osm_shared: True, match type 1:n). Exactly 3 CityGML Building records point to this same OSM entity.

### Evidence
- SRC_022c9f4ad7d0 | edges & properties_json | osm_shared=True, 3 CityGML building edges point to OSM

## bfd1e592-4607-42fb-8fe7-86e550aea120

For spaces aggregated by 1.korrus, the sum of valid decimal-comma AR_Ruum.120_Pindala values is 861.40 m² across all 50 spaces.

### Evidence
- SRC_9d189c949620 | IfcSpace 1.korrus & AR_Ruum.120_Pindala | 50 spaces on 1.korrus sum to 861.40 m²

## bfdf71bf-e4e9-48f4-bc0d-b2baa5e75dd7

Buildings SDDFJ7GK1S2X and 9WPKDNWAN51G are both linked to 59 Rue de la Drève (address ID 59350_9427_00059). No, a shared address is not sufficient to merge them, as separate physical structures often share a street address.

### Evidence
- SRC_c49f7085fa41 | SDDFJ7GK1S2X, 9WPKDNWAN51G | both linked to 59350_9427_00059 (59 Rue de la Drève)

## bfeed801-877e-4950-bc4e-49009bb9be09

trips.txt contains 36,042 total trip IDs, of which 2,746 are active on Wednesday 4 November 2026. The full-file count cannot stand in because it aggregates schedules across different days, seasons, and inactive service calendars.

### Evidence
- SRC_26d049dc8687 | trips.txt | 36042 total trip IDs in trips table
- SRC_dd4d119167a0 | calendar.txt | 2746 trip IDs active on 2026-11-04

## c13d0d1b-150b-42cb-9cbe-e496116e36f3

Park tree 00008100_00229d31 and street tree 00008100_0015058f have the smallest planar centre-to-centre distance among positive-crown trees, at 6.72 metres.

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | Park tree 00008100_00229d31 coordinates
- SRC_9ca54b6f58c8 | strassenbaeume.gpkg | Street tree 00008100_0015058f coordinates, distance 6.72 m

## c14dc2ce-17ad-44b0-94ef-83719e204a98

The old range (2005–2020) contains 16 calendar years, and the new range (2005–2023) contains 19 calendar years. The new range is 18.75% longer than the old one.

### Evidence
- SRC_bcf6d961527d | Table 2, page 15 | Old: 2005-2020 (16 years), New: 2005-2023 (19 years)
- SRC_bcf6d961527d | Calculation | (19 - 16) / 16 = 18.75% longer

## c179c7e1-a7fd-4925-a2ef-73b5065b96c4

Under Excel's 1900-system spreadsheet serial convention (1899-12-30 plus 46,173 days), serial 46173 represents the calendar date 31 May 2026. The certificate year itself (2025) is not an expiry date; Display Energy Certificates in Ireland are valid for one year from evaluation, so the 2025 assessment remains valid until 31 May 2026.

### Evidence
- SRC_cbb06cd08102 | Valid Until column | Numeric serial 46173 maps to 2026-05-31
- SRC_965feae5515b | Calculation conventions | Serial date convention 1899-12-30 plus numeric days

## c1c9e15a-af5b-4305-8df0-86bf5af010a1

On Sheet 2 along Fremont Street, the two company-specific main sizes shown are the Huachuca Water Co.'s 7" main (also noting 5" pipe) and the City Water Works Co.'s 4" main (also noting 2" water pipe). This is not necessarily inconsistent with the supply note, because the supply note describes the 7-inch bulk transmission supply line from the reservoir to town limits, whereas the street plans show municipal distribution mains and service branches of various diameters (7", 5", 4", and 2").

### Evidence
- SRC_cd7894632d0a | Sheet 2 Fremont Street | Huachuca Water Co. 7" main and City Water Works Co. 4"
- SRC_78ae4e9d8616 | Sheet 1 Water Facilities Note | 7" transmission pipe from reservoir to town limits vs

## c249ed1f-b670-43f2-8f39-99509c9e9d5c

Worksheet cell I32 contains 6.366, while Y1 in the matching CSV record contains 6.37. They are 0.004 apart (6.370 − 6.366 = 0.004).

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, cell I32 | value is 6.366
- SRC_a08b15340994 | row matching feature tuple | Y1 value is 6.37 (difference 0.004)

## c27d5b4e-15a5-4f89-a257-460146c89d4e

Across the 431 assessed bus stops in Burgos, exactly 67 stops (15.55%) were equipped with digital bus information displays (NCS.8). Of those 67 displays, exactly 0 (0.0%) offered an audible announcement system or sound device (NCS.9) for visually impaired passengers.

### Evidence
- SRC_4007ccef1d66 | Results, p. 15 | 67 stops (15.55%) have digital information displays

## c2c73306-bc32-4e93-b46f-b7e36c191a17

The slide should state 2021. October 2022 is merely the publication/file-creation date for the annual 2021 observation year.

### Evidence
- SRC_64eab3416b2b | Attribution.txt | Annual map series observation year is 2021

## c3724348-95af-4eba-95ba-0859f965c6fe

The recorded x and y coordinates are projected eastings and northings in US survey feet under the Washington North State Plane Coordinate System (NAD83 2011), and z coordinates are orthometric heights in US survey feet above NAVD88. You cannot put raw x/y values straight into a longitude/latitude map; they must first undergo coordinate transformation to WGS84 geographic coordinates.

### Evidence
- SRC_ba4d4f7707e8 | horizsys & vertdef | SPCS Washington North NAD83 (2011) and NAVD88 in US
- SRC_43a81f2c544c | point coordinates | values range around X ~ 1.266M ft and Y ~ 222k ft

## c402917d-9505-4a3a-83ed-84ac954bbc67

Non-crop green vegetation covers 1,429.8 km² (58.46% of valid area). If cropland (farms, class 40: 438.1 km², 17.91%) is included, total green area is 1,867.9 km² (76.37%). Clarify whether farms are included.

### Evidence
- SRC_1c7414e9a264 | Classes 10-30,90 vs 40 | Non-crop: 1,429.8 km² (58.46%); with cropland: 1,867.9

## c40b8c03-8bb6-4e5a-bc52-ae6deffd25e3

The worksheet that actually contains the data is 'Φύλλο1'. It contains exactly 768 nonempty samples (data rows 2 to 769) and 10 data columns (columns A to J: X1 to X8, Y1, and Y2).

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1 | 768 nonempty sample rows and 10 data columns (A-J)

## c487c2b9-d057-43a2-b573-9a5d10ecdbd8

Exactly 110 rows have the string '0.00E+00' in the ID field. No, we should not treat them as one tree; '0.00E+00' is an unassigned placeholder or corrupted scientific notation export across distinct tree locations.

### Evidence
- SRC_a9426f7d7b10 | ID column | 110 rows with '0.00E+00'; distinct survey entries with

## c55d7801-50a3-4aa7-b6ff-13dff7112ce8

Among the six study areas, Inspection corridor has the highest share of raw height differences >= 6 m at 29.02% (with a qualifying area of 3,752.50 m² across its 12,929.62 m² support). Ranking by share: Inspection corridor (29.02%), North quay (24.17%), Eastern blocks (16.85%), Harbour-crossing (1.10%), Southern jetty (0.83%), and Northern pocket (0.74%).

### Evidence
- SRC_6341327af7f5 | surface.tif & SRC_d6fbb6c886a0 | Inspection corridor has 60,040 qualifying pixels out of
- SRC_157f7bbe36d1 | StudyAreas.geojson | Inspection corridor ranks #1 by percentage share despite

## c57af44e-18cd-4844-9038-d12e8f0d59b7

The published growth figure for maximum kVA in 1978/1979 is 0.0423 (4.23%). No, we cannot independently reconstruct it from this workbook because 1978/1979 is the first supplied row and no preceding 1977/1978 peak record is provided.

### Evidence
- SRC_2c00a653a45a | row 2, column C | published growth is 0.0423 without preceding baseline

## c63a9596-b88e-4245-a1f6-2d3b2584091d

No. The pflanzjahr field indicates when the tree was planted in its current municipal location, not its biological germination age, and filling missing values with zero would falsely assign trees a biological age of 2,026 years.

### Evidence
- SRC_6d18ee871a91 | pflanzjahr | pflanzjahr records municipal planting year not biological
- SRC_d4e2d2d292c6 | ReadingGuide.txt | use native nulls without filling missing field values

## c667a09c-d10d-4801-a2e3-090bb9ede5ae

For 2014/2015 through 2018/2019 combined, the volume-weighted loss percentage is 7.93% (total purchases of 55,408.32 GWh minus sales of 51,016.78 GWh divided by purchases). This compares very closely to the simple average of the five published annual loss percentages (7.92%).

### Evidence
- SRC_2c00a653a45a | 2014/2015-2018/2019 aggregate | Volume loss: 4,391.54 GWh / 55,408.32 GWh = 7.93%
- SRC_2c00a653a45a | Percent loss (%) column average | Simple average of five years = 7.92%

## c68a97aa-1c55-4087-96de-99371ab0f789

of 255 firms is 49.02%. There were 130 firms outside that information-recipient group.

### Evidence
- SRC_78771532494d | excerpt page 24 | 125 out of 255 firms (49.02%) received monitoring

## c6ae47a0-ce41-492d-9cbf-1cfb0b135d6d

Room 3-1 has a modelled horizontal body footprint area of 25.25 m², while its reported custom-area label in AR_Ruum.120_Pindala is "25,2".

### Evidence
- SRC_9d189c949620 | IfcSpace 3-1, Body geometry & AR_Ruum.120_ | modelled geometric area 25.25 m², recorded label '25,2'

## c718ec3d-c8eb-4404-86c9-769685523323

For a 41.2 m² wall, line 3 (Window_to_Wall_Ratio 30%) gives 12.36 m² of glazed area, and line 4 (Window_to_Wall_Ratio 50%) gives 20.60 m² of glazed area. The glazed area increase from line 3 to line 4 is exactly 8.24 m².

### Evidence
- SRC_e962e3fc4df4 | line 3 and line 4, Window_to_Wall_Ratio | line 3 is 30%; line 4 is 50%
- SRC_89ab1f7a4441 | ReadMe sheet, row 21 | Window_to_Wall_Ratio unit is %

## c7c8644a-ae35-4816-99fd-6caeb29b1b22

The survey was flown between 7 June 2019 and 21 September 2019 (June–September 2019). The 22 November 2019 date in the LAZ header is the file creation/processing date, not the flight date.

### Evidence
- SRC_f0fbee606ae6 | temporal_coverage | Survey flown 2019-06-07 to 2019-09-21 by Bluesky
- SRC_f0fbee606ae6 | header creation date | 22 November 2019 reflects post-processing creation

## c86fc038-81d4-468f-8a56-9febb3f4d6fc

No, the parking object should not be deleted as nonexistent. The flags matched=false and unmatched_reason=no_containing_building simply mean that this outdoor bicycle parking facility does not sit inside an enclosed CityGML building footprint. It is a genuine, verified outdoor facility mapped in OpenStreetMap.

### Evidence
- SRC_022c9f4ad7d0 | nodes (osm:relation/14189463) | matched=false with unmatched_reason=no_containing_building
- SRC_37c01579003b | Section 5 | Unmatched reason indicates topological relation to

## c885caff-f37f-4e74-9ae8-e54d6fe7294b

Using the decoded coordinates of the complete closed LoD 2.2 solid, the enclosed volume of focus building NL.IMBAG.Pand.0503100000004563 is exactly 582.1 m³ (specifically 582.116 m³, closely matching the precomputed b3_volume_lod22 attribute of 582.2 m³).

### Evidence
- SRC_535ab8cab643 | CityObjects NL.IMBAG.Pand.0503100000004563 | Decoded LoD 2.2 solid mesh boundaries give enclosed

## c8c2bd93-289e-4b8e-a207-670343edb75c

No, we cannot present the 2025 total as all UK road incidents: the dataset excludes Northern Ireland (which is reported separately by the PSNI) and excludes non-injury damage-only collisions (which are not reportable under STATS19). An accurate description is: 'Personal injury road collisions reported to police forces on public roads in Great Britain during 2025.'

### Evidence
- SRC_6ff2cf7300da | Analysis conventions | STATS19 covers Great Britain only (excluding Northern
- SRC_f52a2b9b119f | STATS19 Data Guide | Scope is restricted to personal injury collisions on

## c937a180-04c7-4688-99ae-5893afa8fe8e

Yes, projected coordinates are available: exactly 0 rows have complete Latitude/Longitude pairs (all 7,683 are null), whereas 7,679 rows have complete Coord_X/Coord_Y pairs (4 rows missing).

### Evidence
- SRC_18ad7d6486a3 | outremont.csv | 0 complete Lat/Lon pairs; 7,679 complete Coord_X/Coord_Y

## cb6085a2-4b85-4a7a-aef3-980c635972e8

In the mapped northern extract of eThekwini, Tree cover occupies 949.8 km², representing 46.46% of the valid mapped area (2,044.2 km²).

### Evidence
- SRC_a062e48f5968 | Class 10 (Tree cover) | Area: 949.8 km², Share: 46.46%

## cba0c12d-9d72-4340-bbbb-0791999a7ef0

No. An empty min_transfer_time represents an unspecified transfer duration, not a declared zero-second transfer.

### Evidence
- SRC_acc30d17ad8d | ReadingGuide.txt | Empty numeric fields are not zero

## cc0f0c5f-c5de-4013-9484-06776912fa48

The mean of the reported MT_162 power values for 16 January 2012 is 391.34 kW (sum of 37,568.40 kW divided by 96). Your colleague obtained 97.83 by dividing the daily kWh energy total (9,392.10 kWh) by 96, which mistakenly divides average power by 4 again instead of computing the average kW load.

### Evidence
- SRC_c895480d4a54 | date 2012-01-16, MT_162 | mean power is 391.3375 kW (391.34 kW)
- SRC_320634154ffe | additional_info.summary | values are in kW; daily kWh divided by 96 gives

## cd09af7f-4610-459d-9c99-324121cba342

No, DHP is not the height of the tree. DHP stands for 'Diamètre à Hauteur de Poitrine' (diameter at breast height), which measures the trunk diameter in centimetres. The 1.4 m mentioned in the documentation specifies the standard height above ground level at which the trunk diameter measurement is taken.

### Evidence
- SRC_38ac8a9325e9 | page 2-3, DHP | 'Mesure du Diamètre du tronc d’un arbre à la Hauteur de
- SRC_0de361fa3c73 | DHP column | numeric values represent trunk diameters in centimetres

## cd0ab38e-7bf4-4b2b-87c2-1e4c4392ed4f

Within Historical weather records, the mean EUI for Renewable_Energy_Usage=No is 266.23 kWh/m², and for Renewable_Energy_Usage=Yes is 186.68 kWh/m², giving a difference (Yes minus No) of -79.55 kWh/m² (an absolute difference of 79.55 kWh/m² lower). This observational difference does not isolate the causal effect of installing renewables, as buildings in the two groups differ systematically across thermal envelope, HVAC specifications, and archetype parameters.

### Evidence
- SRC_e962e3fc4df4 | Weather_File='Historical' | Renewable_Energy_Usage=No mean is 266.23 kWh/m²; Yes mean
- SRC_63cc71defad6 | SourceNote.txt | parametric simulation batch with multiple simultaneous

## cd37a3a8-824a-4e72-8d72-7c329b68a6e6

The Fire Department note records 2,000 feet of hose and 3 independent hose carts. Splitting the hose length evenly across the 3 independent carts gives 666.67 feet (or 666 2/3 feet) per cart, which equals exactly 203.20 metres (using 1 foot = 0.3048 metres).

### Evidence
- SRC_78ae4e9d8616 | Sheet 1 Fire Department Note | 1 Hand Fire Engine, 3 Independent Hose Carts, 2,000 ft of
- SRC_6bc0da1d4d44 | Analysis conventions | Hypothetical drill splits 2,000 ft evenly among 3 carts

## cd9a942f-200a-401b-b758-1199c1f0159f

No, it is not literally true for every date label in the supplied file. While all 1,460 intermediate dates contain exactly 96 readings, the endpoints differ: 2011-01-01 has only 95 rows (starting at 00:15:00) and 2015-01-01 has only 1 row (at 00:00:00).

### Evidence
- SRC_c895480d4a54 | date grouping | 2011-01-01 has 95 rows; 2015-01-01 has 1 row; 1460 days
- SRC_320634154ffe | additional_info.summary | publisher notes 96 measures per day

## cdfaa432-cabe-4caa-b8ae-76bc16a9ef19

Within 100 metres of Flagstaff platform 1 (stop 10920), there are 13 total location records: 5 are stop/platform-coded (stops 10920, 10921, 12195, 12196, 26168), and collapsing them by parent_station leaves exactly 1 station key (vic:rail:FGS).

### Evidence
- SRC_9d999a4195e2 | stops.txt | 13 location records, 5 stop/platform rows, 1 distinct

## ce6bdea1-87d3-4dc1-a773-3396a8583816

Exactly 12,985 cells have both teaching-grid values present. In exactly 974 of those jointly valid cells, maximum eligible Z minus minimum class-2 Z reaches at least 30.00 US survey feet.

### Evidence
- SRC_ab27302fdbf5 | joint cell analysis | eligible_max is populated in 12,985 joint cells
- SRC_eef2ede17e57 | joint cell analysis | class2_min difference reaches at least 30 ft in 974 cells

## cea935a4-3a8d-44ad-b69e-ab35ab12b091

No. The supplied catalogue metadata defines Y1 simply as 'Heating Load' and Y2 as 'Cooling Load' with units declared as null; it does not establish annual kWh per square metre (kWh/m²).

### Evidence
- SRC_584fe4da9221 | variables Y1 & Y2 | units attribute is null
- SRC_ef090e9a42da | SourceGuide.txt | do not add an unprovided physical energy/area unit

## cee8c4bd-44aa-43ca-8532-9a12d44e760b

On 28 December 2026 (public holiday), service T5_2 is removed by calendar_dates, leaving service UY active, which provides 1,992 trips.

### Evidence
- SRC_a499bf6a5ce6 | calendar_dates.txt | Service T5_2 exception_type 2 on 20261228
- SRC_26d049dc8687 | trips.txt | Service UY active with 1992 scheduled trips

## cefa5fad-9554-4632-8649-9349c1359585

For the two buildings linked to 59 Rue de la Drève (SDDFJ7GK1S2X and 9WPKDNWAN51G), their markers are 23.79 metres apart, and their footprints have 0.00 m² overlap.

### Evidence
- SRC_c49f7085fa41 | point | SDDFJ7GK1S2X and 9WPKDNWAN51G marker distance is 23.79 m
- SRC_19befa46a111 | shape | Polygon intersection area is 0.00 m2

## cf900a74-9cb5-4fb4-86ef-812b8c1f32fc

The native coordinates use EPSG:25833 (ETRS89 / UTM zone 33N). For tree 00008100_0014f10e, the WGS84 coordinates are longitude 13.407758, latitude 52.521232.

### Evidence
- SRC_532eef0afda1 | anlagenbaeume.geojson | Native CRS EPSG:25833
- SRC_9f709e2c940e | anlagenbaeume.gpkg | Tree 00008100_0014f10e transformed to 13.407758, 52.521232

## d04f0ac0-82ea-4bff-9434-c49fe2572435

No, the building was completed on 23 May 2002 (valmistunut: 2002-05-23). The 2016 dates (2016-05-23 creation_date and 2016-10-28 integration_date) are database integration timestamps in the 3D model.

### Evidence
- SRC_022c9f4ad7d0 | properties_json | valmistunut='2002-05-23', creation_date='2016-05-23'

## d05d2011-49c7-4da1-8e38-6276bd84fdfb

Three counties join the list: Samburu, Mandera, and West Pokot. Under vehicle-only, eight counties had mean times over 2 hours; the pragmatic scenario adds these three, bringing the total to eleven.

### Evidence
- SRC_f1eb6591088a | kenya.html / kenya.pdf, Section Results | Samburu, Mandera, and West Pokot identified with mean
- SRC_f1eb6591088a | kenya.html / kenya.pdf, page 12 | Added to Marsabit, Tana River, Turkana, Isiolo, Garissa

## d1fcb9ea-5f9e-4d45-bd19-5fbc4314e86d

No. The TIFF is a rectangular bounding box containing pixels outside the municipal boundary as well as marine waters; counting all cells overstates the municipal land total.

### Evidence
- SRC_64eab3416b2b | spatial extent | Bounding box includes unmasked marine and extra-municipal
- SRC_64eab3416b2b | boundary definition | Requires spatial masking by official municipal polygon

## d223b33d-8094-4d71-b5e2-be018599dc4f

No, filtering solely by route_type=400 is insufficient: 1 replacement-bus route record (route_type=700) would slip through.

### Evidence
- SRC_e461db035eba | routes.txt | Replacement bus routes use route_type 700 and 400

## d27370df-bd30-4577-89ee-eb86fd0487f0

Across all 805 park records where both fields are recorded, 0 disagree: the stored standalter exactly equals 2026 minus pflanzjahr in every case. No, agreement does not tell us the actual date each tree was measured; it only reflects an administrative calculation (2026 minus planting year) rather than an empirical inspection date.

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | 805 records with standalter == 2026 - pflanzjahr

## d28c224c-5098-4b3d-9107-6f960522aa9e

Multiplying the last row's normalized windspeed 0.1343 by 67 yields 8.9981 (or 9). No, the supplied documents do not establish that its physical unit is metres per second.

### Evidence
- SRC_9653e8986c3b | hour.csv | Last row windspeed 0.1343 * 67 = 8.9981; physical unit

## d2df0ea3-2a39-4e34-b892-ca54cdd0a6ff

No, there are not twice as many trees. Each tree in the 3D inventory is represented by two separate 3D part features: a trunk (Stamm) and a crown (Krone). Therefore, 150,129 trees produce exactly 300,258 3D part features (150,129 × 2 = 300,258).

### Evidence
- SRC_48dbc4d94819 | numberOfFeatures | 300,258 total 3D part features
- SRC_2af3e1e5670c | inventory.geojson | 150,129 inventory tree points (two 3D parts per tree)

## d3f45957-5a8b-4fbe-a92d-c04cee8629ac

February 2024 had the largest climate correction in magnitude, with a signed adjustment of +7,792.00 GWh (consommation_corrigee_grdf of 33,639 GWh vs raw 25,847 GWh).

### Evidence
- SRC_caab194617f5 | row mois_annee=2024-02-01 | correction_climatique_grdf: +7,792.00 GWh
- SRC_caab194617f5 | row mois_annee=2024-02-01 | Largest monthly magnitude in 2024

## d400e19a-95e2-4bb3-9b56-f1ab53b17d94

The 10 km site falls inside the coastal extension, which explicitly covers 25 km of coastal waters offshore, while the 30 km site falls outside.

### Evidence
- SRC_bcf6d961527d | Section 3.3, page 14 | Extended to cover 25 km of coastal waters
- SRC_bcf6d961527d | Table 2, page 15 | Sea coverage: 25 km coastal zone

## d52e8a63-fdd4-458c-b672-162f4b3f2b4b

Yes, they retain different counts: Height > 0 retains 16,139 records, whereas Act_height > 0 retains 15,876 records (a difference of 263 records).

### Evidence
- SRC_3670aa7c7878 | Height, Act_height fields | Height>0: 16,139 records; Act_height>0: 15,876 records

## d63c8f87-d07d-4ab4-b7e5-b04cddfe938f

For the eThekwini northern extract, Built-up (class 50) occupies 382.4 km², representing 18.71% of the total valid area including water.

### Evidence
- SRC_a062e48f5968 | Class 50 (Built-up) | Area: 382.4 km², Share: 18.71%

## d649ef35-58ef-4115-b2e7-40e86462cf5d

fid values (1 to 395) occur in both GeoPackage files. These matches do not identify the same trees; fid is an arbitrary autoincrement primary key local to each file.

### Evidence
- SRC_9ca54b6f58c8 | strassenbaeume.gpkg | fid ranges 1 to 395
- SRC_9f709e2c940e | anlagenbaeume.gpkg | fid ranges 1 to 838

## d649ff0a-ec75-45ff-9289-47d00b2f7c4c

No. The cover sheet states that consumption values up to 2019 were rounded to the nearest 100 kWh (and sample sizes to the nearest 10), whereas from 2020 onward they are published unrounded.

### Evidence
- SRC_ca354360133e | Cover sheet, Units and no data, row 25 | Values up to 2019 rounded to nearest 100 kWh
- SRC_ca354360133e | Cover sheet, Units and no data, row 25 | Values provided unrounded from 2020 onwards

## d786546b-73ee-4896-a77c-05cfed583358

There are exactly 1,264 records in the vegetation inventory with the exact OsmVegetation label. These records represent mapped vegetated land features (including multipolygon relations and way enclosures such as parks, woods, scrub, and grassland), not counts of individual trees.

### Evidence
- SRC_022c9f4ad7d0 | nodes | SELECT COUNT(*) FROM nodes WHERE labels_json LIKE
- SRC_37c01579003b | Section 3 | OsmVegetation features represent polygon and multipolygon

## d808f079-7d42-4e95-ba5e-810bbf1ee935

In 2018/2019, 714.83 GWh of purchased energy was not sold (purchased: 11,031.57 GWh; sold: 10,316.74 GWh), representing 6.48% of total energy purchased.

### Evidence
- SRC_2c00a653a45a | row 2018/2019 | Gap: 11,031,568,000 - 10,316,742,425 = 714,825,575 kWh
- SRC_2c00a653a45a | row 2018/2019, Percent loss (%) | 6.48% of purchased energy

## d8839dcf-cf61-4820-9ad6-b87c0b1d816e

No, it is not a six-figure load. The value 158,006362672322 uses a European comma decimal separator, representing approximately 158.01 kW (not 158,006 kW). The field measures average electric power consumption in kilowatts (kW) over the 15-minute interval.

### Evidence
- SRC_c895480d4a54 | row 2, MT_162 | raw string '158,006362672322' uses comma decimal delimiter
- SRC_320634154ffe | variable_info | values are float consumption in kW

## d8a4bdae-c519-464c-a460-d65218c68567

Against the paper's criteria: (1) The 1.60 m pavement width passes item CA.4 (requires minimum 1.50 m). (2) The 90 m crossing distance passes item CA.5 (requires step-free road crossing less than 100 m away). (3) The 0.85 m shelter entrance fails item CS.3 (requires minimum clear step access width of 0.90 m).

### Evidence
- SRC_4007ccef1d66 | Table 3, p. 8 & p. 10 | CA.4 min pavement width 1.50m; CA.5 crossing distance

## d91eaaf6-a65d-4245-a5eb-92e0f1b0bdde

The ground area covered by at least one circle (the union area) is 570.11 square metres (or 571.32 m² analytical, avoiding double-counting the 188.94 m² overlap).

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | Union area of circular crowns for 0029b9f2 and 0029b9f6

## d9a580f4-d7dd-480e-b48c-c941165ef1cf

No, neither LaSalle (borough code 13) nor Saint-Laurent (borough code 27) is present in the consolidated CSV we received. The ARROND column contains only 13 distinct codes: 1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 16, 24, and 25.

### Evidence
- SRC_0de361fa3c73 | ARROND column | distinct codes are 1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 16, 24
- SRC_802b7f615d88 | rows 12 and 18 | coverage table marks LaSalle (13) and Saint-Laurent (27)

## da72f4f8-abdc-4e6a-9c30-c346b7f60e41

Within the North quay study area, exactly 19,654.38 m² of selected raster support (314,470 pixels) has a raw height difference of at least 6 m, representing 24.17% of the area's 81,307.12 m² total selected support.

### Evidence
- SRC_6341327af7f5 | surface.tif & SRC_d6fbb6c886a0 | 314,470 pixels in North quay have raw DSM-DTM >= 6m
- SRC_4d4d5999b8ba | Analysis definitions | 314470 * 0.0625 m² = 19654.38 m², representing 24.17% of

## da7eabdb-9533-4cca-8234-a28f4f4997bf

No, you cannot label these two grids as official USGS terrain and surface products, nor use their difference as an individual-tree height inventory. The Reading Guide explicitly notes that these arrays are organizer-authored teaching aggregations without USGS-standard interpolation, void-filling, or crown segmentation.

### Evidence
- SRC_736da2a3bcf3 | Teaching grids | 'These organiser-made grids are not official USGS DEM/DSM
- SRC_ba4d4f7707e8 | metadata | official elevation products require calibrated

## dab8e25e-5ac1-4d8a-9c83-cce908ed0339

The nearest other register entry is WD-10650, at a planar distance of 4.93 metres in our EPSG:2056 model.

### Evidence
- SRC_6d18ee871a91 | baumnummer=WD-10650 | nearest neighbor at Euclidean distance 4.93 m

## dbfb57b5-9b07-4db2-a74f-782ef565445e

Room 3-1's body has a minimum model-world Z of 14.30 m, a maximum model-world Z of 17.30 m, and a vertical span of 3.00 m (extrusion height 3,000 mm above 14,300 mm site datum).

### Evidence
- SRC_9d189c949620 | #83 (Z=14300.) & #10574 Brep (height 3000. | min Z=14.30 m, max Z=17.30 m, span=3.00 m

## dc0d0f68-8574-4db3-8abc-3d00abe65431

The asterisks refer to the map note indicating that only one side of the street is shown. Neither entry can be treated as a promise that both sides of Fourth Street are shown.

### Evidence
- SRC_78ae4e9d8616 | Sheet 1 | Map key note: 'X / * Indicates only one side of Street

## dd3d19ec-456f-441c-b097-b428b9d82180

Exactly 1,029 DCC records have no Height value (null / blank), representing 6.45% of the 15,962 records in the complete DCC export.

### Evidence
- SRC_a9426f7d7b10 | DCC.json | 1,029 records have missing/null Height out of 15,962
- SRC_36c9e32d5795 | Analysis conventions | Categorical height completeness checks in DCC

## dddf2c7b-42f8-4e51-86ea-b083553083a8

Among DCC records with a height band, exactly 14,933 records are usable, yielding a mean of 8.98 m (8.9771 m) from the bands' lower edges (0, 5, 10, 15, 20, and 25 m). These bands cannot give a finite upper bound or exact observed mean because the highest band is open-ended ('Over 25m' has no defined finite ceiling), and discrete interval categories cannot reconstruct continuous observed measurements.

### Evidence
- SRC_a9426f7d7b10 | DCC.json | 14,933 records have categorical height bands with
- SRC_36c9e32d5795 | Analysis conventions | Open-ended upper categories preclude finite upper bounding

## de08df4b-65a6-42ac-a35f-55b7b7cae391

Among green-space users, exactly 37 users (64.91% of 57 users) visited at least once a week: Daily (8), 1x/week (14), 2–3x/week (13), and 4–5x/week (2).

### Evidence
- SRC_1613187ceffd | accra.html / accra.pdf, Table 3, page 8 | Daily (8) + 1x/wk (14) + 2-3x/wk (13) + 4-5x/wk (2) = 37
- SRC_1613187ceffd | Calculation | 37 / 57 = 64.91%

## de16b9dc-cf59-4338-9a34-6a763a01d802

The single whole-number count is 297 bus stops. The two denominators are 431 (the total number of surveyed stops, 297/431 = 68.91%) and 405 (the stops with identification, excluding 26 unidentified stops, 297/405 = 73.33%).

### Evidence
- SRC_c0d5c6198792 | burgos.html / burgos.pdf, Section 3.1 | 297 of 431 total stops meet critical access (68.91%)
- SRC_c0d5c6198792 | burgos.html / burgos.pdf, Section 3.1 | 297 of 405 identified stops meet critical access (73.33%)

## deb66739-7394-48be-8abe-3f1b1c262f55

No, maximum kVA was not exactly unchanged. Maximum kVA was 1,585,122 in 1996/1997 and 1,585,060 in 1997/1998, which is a decrease of 62 kVA; the published growth figure of 0.0 reflects rounding to one decimal place.

### Evidence
- SRC_2c00a653a45a | rows 20 & 21 | 1996/1997: 1,585,122 kVA; 1997/1998: 1,585,060 kVA

## ded0a7ba-148b-419e-92e7-e599850b1da1

CityGML records 6 storeys (kerroksia: 6.0), while OpenStreetMap records 7 storeys (osm_building_levels: 7). This discrepancy stems from differing floor counting conventions (e.g. attic/mechanical penthouses). Report both figures.

### Evidence
- SRC_022c9f4ad7d0 | properties_json | kerroksia=6.0 (CityGML) vs osm_building_levels=7 (OSM)

## df8a0d48-bb57-404e-9085-c1d51c255fac

There are 1,233 distinct registered trees: 838 park trees and 395 street trees. The GML, GeoJSON, and GeoPackage downloads are alternate formats of the same records, not additional sampled trees.

### Evidence
- SRC_19438b79f2d9 | SourceGuide.txt | Alternate formats are multiple representations of
- SRC_9f709e2c940e | anlagenbaeume.gpkg | 838 distinct park trees and 395 street trees

## e09a874e-c818-4cb0-943d-6c846c52a218

The Historical weather group contains 408,670 rows, and the 2030 weather group contains 403,966 rows. The 2030 label does not mean we have observed smart meter readings from the future; it signifies simulated building energy consumption using future projected climate weather files.

### Evidence
- SRC_e962e3fc4df4 | Weather_File counts | Historical: 408,670 rows; 2030: 403,966 rows
- SRC_89ab1f7a4441 | ReadMe sheet, row 3 | 'Weather_File: Contains climate data used for simulating

## e0f35594-ee5d-485d-af88-bfa9d10ac27a

A bidirectional assumption yields 36 seconds, whereas the true directed step-free return requires 162 seconds (via BR1 and lift LI2). The developer's assumption understates the return time by 126 seconds.

### Evidence
- SRC_4777e72e4288 | pathways.txt | Directed step-free return is 162 s (36+66+60), bidi

## e107d082-c482-4299-b54b-fccd7273f6ba

Exactly 41 period records are populated. The first period label is '1978/1979' and the last period label is '2018/2019'.

### Evidence
- SRC_2c00a653a45a | rows 2 to 42 | 41 populated records from 1978/1979 to 2018/2019

## e14504f8-a74a-416f-92a4-11452a9b7ae4

Under the paper's NDVI formula (NIR - Red) / (NIR + Red), Landsat 8 uses Band 5 for NIR and Band 4 for Red, yielding an NDVI of (0.42 - 0.18) / (0.42 + 0.18) = 0.24 / 0.60 = 0.400. You would not use those same band numbers for Landsat 7; for Landsat 7, the paper specifies Band 4 for NIR and Band 3 for Red.

### Evidence
- SRC_1613187ceffd | Methods, p. 5 | Landsat 8 NDVI formula uses Band 5 (NIR) and Band 4

## e19d4f2f-f0bc-40c2-a14d-536a6180af31

months are populated: January, February, March, and April. The sum of those 4 recorded months is 1,760,368 kWh.

### Evidence
- SRC_d438cf185918 | historic-monthly.csv | 4 months populated (Jan-Apr 2011) summing to 1,760,368

## e1ade73c-f653-4521-9d30-ae5749ab6a93

At Civic Offices, the annualised heating-plus-electricity proxy was 12,406,111.82 kWh in 2022 (40,862 m² × [81.42 + 222.18] kWh/m²/yr) and 11,628,099.34 kWh in 2025 (40,862 m² × [83.13 + 201.44] kWh/m²/yr), representing a decrease of -6.27% (-778,012.48 kWh). This net change alone does not demonstrate a retrofit saving: DEC operational intensities vary with annual weather severity, occupancy, equipment usage, and operating hours, which cannot be attributed to structural retrofit interventions without normalized verification.

### Evidence
- SRC_7001d790487c | Civic Offices | 2022 proxy: 40862 * (81.42 + 222.18) = 12,406,111.82 kWh
- SRC_cbb06cd08102 | Civic Offices | 2025 proxy: 40862 * (83.13 + 201.44) = 11,628,099.34 kWh

## e321b7aa-0731-4147-a121-e851c3f1ed78

No, the DCC export contains no per-record observation or survey date column. No, the portal's file-update date cannot stand in for that, as portal upload dates reflect administrative export times rather than individual tree inspections.

### Evidence
- SRC_a9426f7d7b10 | Tabular fields & metadata | No per-record observation date; portal date is not

## e356b57c-4639-449c-a732-ed80bd5cb6c8

Non-crop vegetation (classes 10, 20, 30, 90, 95, 100) covers an area of 1,429.8 km² in Cape Town, representing a 58.46% share of the valid municipal mapped area.

### Evidence
- SRC_1c7414e9a264 | Classes 10,20,30,90,95,100 | Area: 1,429.8 km², Share: 58.46%

## e386822f-1c08-4bb0-b126-f212ba20aa83

The tile yields an actual density of 24.05 points per square metre (24,049,593 points / 1,000,000 m²). This does not prove the 16 ppm specification wrong, as 16 ppm is a nominal pulse minimum and swath overlap naturally increases recorded density.

### Evidence
- SRC_f0fbee606ae6 | point count / tile area | 24,049,593 points / 1,000,000 m² = 24.05 ppm
- SRC_f0fbee606ae6 | publisher_metadata.json | 16 ppm nominal specification reflects pulse capture target

## e3e2463b-4ce6-4e60-9577-922d07329f5a

The total measurable footprint area across the 98 polygon buildings is 1.70851 hectares (17,085.10 m²).

### Evidence
- SRC_19befa46a111 | Buildings.geojson | Sum of 98 polygon areas is 17,085.10 m2 = 1.70851 hectares

## e4482190-43fb-48bb-9a7b-7d239e295bc4

One 10-by-10 US survey foot grid cell covers exactly 9.29 square metres (specifically 9.2903 m²). Because 1 US survey foot equals exactly 1200/3937 metres (approximately 0.3048006 m), the 10-foot cell dimension equals 3.048006 m, yielding (3.048006 m)² = 9.2903 m² (not 100 m²).

### Evidence
- SRC_736da2a3bcf3 | US survey foot conversion | 'a US survey foot is exactly 1200/3937 metre...
- SRC_eef2ede17e57 | raster geotransform | pixel size is 10.0 x 10.0 US survey feet

## e49b1535-c05f-4a3f-8406-2cf9f02ebebb

No. The Built-up class includes roads, paved yards, parking lots, and open sealed ground, not just rooftop surfaces, so it substantially exceeds available roof area.

### Evidence
- SRC_64eab3416b2b | Built-up class 50 | Class encompasses all artificial sealed surfaces

## e55936f2-2a19-4bb9-8b3b-98dd0e9406dd

The January through April subtotal was 1,888,208 in 2010 and 1,760,368 in 2011, representing a 6.77% decrease relative to 2010.

### Evidence
- SRC_1ca120860499 | Jan-Apr 2010 vs 2011 | 2010: 1,888,208, 2011: 1,760,368, change -6.77%

## e55bfe8f-0e84-4b72-8b15-97cd53d43fd1

Exactly 4,162 register locations are marked 'Unbekannte Qualität' in the genauigkeit attribute. No, that label explicitly denotes unknown survey quality and does not justify treating the records as accurately surveyed points.

### Evidence
- SRC_6d18ee871a91 | genauigkeit | 4,162 records marked Unbekannte Qualität
- SRC_d4e2d2d292c6 | ReadingGuide.txt | do not treat unverified or unknown quality labels as

## e626d735-baf0-448a-bad5-392285853893

For 2018/2019, energy sold per reported customer account is 13,275.22 kWh (10,316,741,850.16 kWh / 777,143 accounts). No, that number cannot be presented as average household electricity use because total energy sold includes large commercial, industrial, and municipal power consumers.

### Evidence
- SRC_2c00a653a45a | row 42 | 10,316,741,850.16 kWh / 777,143 customers = 13,275.22

## e634b339-4a59-4f8f-ba04-4cad27abf78b

Exactly 202,172 cells moved from Tree cover (2020) to Built-up (2021), representing an area of 14.39 km².

### Evidence
- SRC_64eab3416b2b | Class 10 to 50 transition | 202,172 cells, 14.39 km²

## e65bfa59-eb8c-4f35-9f86-dabdbe1c5e08

Roughly 97.72% of CG81TDJ17AXG lies on parcel 59350000MP0409. No, that number does not tell us what percentage of the parcel is built on, as it reflects building coverage by parcel, not parcel area covered.

### Evidence
- SRC_73c107c36dd2 | CG81TDJ17AXG | plot 59350000MP0409 bdg_cover_ratio is 0.977173 (97.72%)

## e6b6f2b8-ab2e-44e1-b565-65613353a331

Exactly 0 day_of_week codes disagree with the actual calendar date across the entire GB collision file (0 mismatches out of 101,525 records).

### Evidence
- SRC_e2c1af58e0f2 | collision-2025.csv | 0 calendar date mismatches across 101525 collision records

## e6b7d302-4e3e-4d09-b719-61467e4d4a99

Start with the current register. The register is the actively maintained operational cadastre updated continuously through 2026 (dateLastUpdated 30.08.2026), whereas the inventory is a static derived research dataset frozen in December 2022.

### Evidence
- SRC_a906ac21f742 | dateLastUpdated | register updated 30.08.2026
- SRC_9695810b87c3 | dateLastUpdated | inventory last updated 15.12.2022

## e6c6b765-b2f8-4f8c-98e7-81d848e73596

records have a missing planting year but a known age. Even if an age were present, derived values do not make the native recorded planting-year field known.

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | 0 records with missing pflanzjahr and valid standalter
- SRC_19438b79f2d9 | SourceGuide.txt | Do not silently fill native null fields

## e6e3b713-90db-4343-87a0-9943d2766acc

No. You cannot report their summed area as the city's total canopy cover. The supplied drawing view is only a bounded native subset of 200 features, and the reading guide explicitly clarifies that a service-wide bounding box header does not override this bounded scope.

### Evidence
- SRC_abecc73b3d4f | crown-drawing-view.geojson | bounded subset of 200 features
- SRC_d4e2d2d292c6 | ReadingGuide.txt | service-wide bbox does not override bounded sample scope

## e7c1c500-77ec-47b5-8a13-79633b11c80a

The highest Z value of 848.75 US survey feet equals exactly 258.70 metres (848.75 × 1200 / 3937 m). You may not describe this as the height of the tallest building above ground; Z measures orthometric elevation above the NAVD88 vertical geodetic datum (sea level), not elevation above local ground level (AGL).

### Evidence
- SRC_43a81f2c544c | max Z | 848.75 US survey feet = 258.70 metres
- SRC_ba4d4f7707e8 | altdatum | elevations referenced to NAVD88 datum, not above ground

## e8127164-224f-4f19-a3c5-f7d217e87d86

Table 5 reports that 406 households (21.2% of 1,914) have green space in the house. However, summing the counts across the five mutually exclusive type categories yields 405 households: trees and flowers (315), lawns (13), trees, flowers and lawns (61), plantation and garden (7), and combination of all five (9). There is an exact unaccounted gap of 1 household between the stated subtotal (406) and the category sum (405).

### Evidence
- SRC_1613187ceffd | Table 5, p. 11 | Reported green space in house n=406; category sum equals

## e825044e-8888-4044-a92b-b85bb38df4b5

Exactly 5 of the 7 storey entities aggregate IfcSpace children (1.korrus: 50, 2.korrus: 60, 3.korrus: 60, 4.korrus: 60, 5.korrus: 55; Vundament and Katus have 0). No, an empty space list for Katus does not prove there is no roof; roofs are modelled as physical elements, not spatial rooms.

### Evidence
- SRC_9d189c949620 | IFCRELAGGREGATES & IFCBUILDINGSTOREY | 5 storeys have IfcSpace children; Katus lacks room

## e84cd432-4729-4742-8034-cc081527d6ff

No, standortnr is not globally unique: exactly 9 park records have standortnr '7' (0 street records). The documented technical primary key is gisid (or gml:id).

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | 9 park records with standortnr 7
- SRC_bcdbe3f3adae | anlagenbaeume.schema.xsd | gisid documented as unique tree identifier

## e8578025-244a-4532-ab70-0562fbc76905

For the Metropolitan Police area in 2025, 1,343 collisions involved a bus or coach (vehicle_type 11), representing 1,361 bus/coach vehicle records (or 1,407 collisions and 1,428 vehicles including minibuses).

### Evidence
- SRC_e2c1af58e0f2 | collision-2025.csv | 1343 collisions involving vehicle_type 11 bus/coach
- SRC_a1c476447c98 | vehicle-2025.csv | 1361 vehicle_type 11 bus/coach records in Met area

## e85a4ad9-f6c9-4748-abb1-23c3f0378726

No, zero trees is completely indefensible for a borough comparison. Anjou is absent from the consolidated inventory because it manages its urban forest using a separate system (SIGMA) rather than the central GDV database, meaning its absence reflects administrative non-integration ('données non disponibles'), not a physical absence of trees.

### Evidence
- SRC_802b7f615d88 | row 9 (Anjou) | system is 'SIGMA', data marked 'données non disponibles'
- SRC_0de361fa3c73 | ARROND column | code 10 (Anjou) is not included in the consolidated file

## e92d0290-d7b3-4887-a971-15eba8df3de0

For Uni Irchel, Winterthurerstr. 190, there are 2,045 register records in total, and exactly 13 have no planting year.

### Evidence
- SRC_6d18ee871a91 | strasse='Uni Irchel, Winterthurerstr. 190' | 2,045 total records, 13 missing pflanzjahr

## e9b4268e-dc91-4653-b959-256d2f634154

Yes, they differ slightly: Tree cover is 13.08% including water (320.0 km² / 2,445.7 km²) versus 13.19% excluding water (320.0 km² / 2,425.3 km²), a difference of 0.11 percentage points.

### Evidence
- SRC_1c7414e9a264 | Class 10 share | 13.08% (with water) vs 13.19% (excluding water); diff

## e9cec25c-ae08-4198-a601-c4dfd9d7c4ac

For 2024, raw GRDF consumption totals 224.95 TWh (224,951.00 GWh) and climate-corrected consumption totals 232.85 TWh (232,846.00 GWh), giving an annual difference of 7,895.00 GWh.

### Evidence
- SRC_caab194617f5 | year 2024 monthly rollup | Raw: 224.95 TWh (224,951 GWh), Corrected: 232.85 TWh
- SRC_caab194617f5 | year 2024 total difference | Difference: 7,895.00 GWh

## e9d24cbb-2e8c-409e-b4c7-4d9a94d35a25

The paper's 'most pragmatic' estimate is Scenario 7. It represents a multimodal journey combining walking from residence across areas lacking passable roads, transferring to motorcycle transport where paths exist, and finally transferring to vehicular transport on the connected road network to reach the nearest urban centre.

### Evidence
- SRC_4a8d9f329087 | Methods & Table 3, pp. 10, 15 | Scenario 7 is the most pragmatic scenario: walking

## eaa5b884-3b36-418f-bbdc-aee93646a5df

The circles have a radius of approximately 0.11 to 0.14 m (nominal ~0.13 m). No, you cannot use that as a measured trunk radius; they are standardized cartographic point symbols used to mark tree coordinates on plans, not physical trunk measurements.

### Evidence
- SRC_277c7db645d0 | position-symbol-view.geojson | circle polygons with mean radius ~0.13 m
- SRC_d4e2d2d292c6 | ReadingGuide.txt | model and drawing symbols do not represent measured trunk

## eb209d73-d2fa-4fa5-931e-88af42ce631f

No. The Dataset node's recorded bounding box spans only approximately 6 m in X (25497748.5 to 25497754.5) and 8.5 m in Y (6676278.1 to 6676286.6), so fitting the map to it would crop out virtually all 2,980 buildings.

### Evidence
- SRC_022c9f4ad7d0 | Dataset node properties | bbox: X [25497748.5, 25497754.5], Y [6676278.1
- SRC_022c9f4ad7d0 | SourceGuide.md | Dataset bbox does not envelop all city buildings

## eb520e72-c648-428a-9d46-975f26d62b66

This involves exactly 1,123,896 records assigned to class 1. No, the classification does not support calling them trees; according to USGS 3DEP specifications, class 1 designates 'processed but unclassified' returns, encompassing buildings, vehicles, utilities, and general above-ground infrastructure alongside vegetation.

### Evidence
- SRC_43a81f2c544c | classification == 1 | exactly 1,123,896 points
- SRC_736da2a3bcf3 | USGS minimum classification definitions | '1 processed but unclassified; 2 bare earth; 7 low noise

## ebc720ee-6186-4357-b812-a8ce8669b930

In 2023, residential gas use was 10.68 MWh per delivery point in Île-de-France and 7.73 MWh per point in Bretagne. Île-de-France was 38.19% higher than Bretagne using Bretagne as the baseline.

### Evidence
- SRC_caab194617f5 | 2023 Résidentiel | IDF: 10.68 MWh/point, Bretagne: 7.73 MWh/point
- SRC_caab194617f5 | 2023 Résidentiel | Difference: +38.19% relative to Bretagne

## ec451de6-5a7c-4394-a169-89cb228e3be0

No, resampling is not needed. Both rasters share the identical EPSG:4326 grid alignment, cell spacing (1/12000°), transform, and extent. The algorithm change affects classification logic, not spatial alignment.

### Evidence
- SRC_64eab3416b2b | GeoTIFF metadata | Identical transforms and pixel alignment in EPSG:4326

## eccb78f2-a4c8-4dba-b1bb-2f7c9c84fe83

Section 3.1 reports 819 million hits and 7.4 million unique visitors, while Section 6 reports 963 million hits and 6 million visitors. The report does not settle which pair is correct.

### Evidence
- SRC_bcf6d961527d | Section 3.1, page 11 | Internet Access: 819M hits, 7.4M unique visitors
- SRC_bcf6d961527d | Section 6, page 23 | Conclusions: 963M hits, 6.0M unique visitors

## ecf3cf0d-7121-41b7-a3eb-dde09d78a388

No, you cannot use these timetables for tomorrow. Although all weekday flags are 1, start_date and end_date in calendar.txt are both 20261103 (3 November 2026 only), defining service strictly for that single date.

### Evidence
- SRC_625739440a7f | calendar.txt | start_date=20261103, end_date=20261103

## eda74293-9623-40e7-96b5-631566291e4e

They should check the Saturday service day (Saturday 7 November 2026, service_id T2_1). The trip is active on that Saturday service day; GTFS times >=24:00 belong to Saturday's operating schedule.

### Evidence
- SRC_26d049dc8687 | trips.txt | Trip 02-BEG--74-T2-3084 uses service_id T2_1
- SRC_dd4d119167a0 | calendar.txt | Service T2_1 is active on Saturday

## ee1d88fb-cfcd-4e76-b9c5-5d5468a4b000

In the CSV, HVAC_Efficiency spans from a minimum of 0.3 to a maximum of 4.5. Exactly 30,960 rows fall below the documented 0.45 lower bound, and 162,061 rows fall above the documented 4.0 upper bound, meaning 193,021 rows fall outside the documented range.

### Evidence
- SRC_e962e3fc4df4 | HVAC_Efficiency column | minimum is 0.3, maximum is 4.5; 30,960 rows < 0.45
- SRC_89ab1f7a4441 | ReadMe sheet, row 12, col 4 | documented range is '0.45 to 4'

## ee3dff0a-88d2-4b97-9d5f-da624fd0154a

Within the North quay polygon boundary, exactly 3,050,313 actual point records are selected from the survey point cloud. Of these selected points, 1,152,209 records carry classification code 2 (ground), representing a 37.77% share.

### Evidence
- SRC_f0fbee606ae6 | survey.laz | 3,050,313 points fall within North quay polygon
- SRC_4d4d5999b8ba | Analysis definitions | 1,152,209 points have classification==2, giving exactly

## ee60e635-6d1b-42d6-a56d-d47a507b2bae

The date with highest demand was 2012-09-15 with 8,714 total rentals. Casual rentals accounted for 3,160 rentals, or a share of 36.26%.

### Evidence
- SRC_7824dbf4af25 | day.csv | 2012-09-15 peak demand: 8,714 total cnt, 3,160 casual

## eedab589-9360-484b-ad87-5480cc248aaf

No, we cannot confidently advertise relation 64489 as an unrestricted public park. Although tagged leisure=park, the record identifies the operator as 'Korkeasaaren eläintarha' (Korkeasaari Zoo), a gated facility subject to operating hours and admission fees rather than a freely accessible municipal public park.

### Evidence
- SRC_022c9f4ad7d0 | nodes (osm:relation/64489) | osm_operator is Korkeasaaren eläintarha and leisure is
- SRC_37c01579003b | Section 4 | Operator metadata qualifies public accessibility of

## ef3377fa-d65a-4382-adaf-c18ee8247cf2

No, tree pits and manhole covers should not be described as having the same condition. On the walking approach, 94.32% of stops meet the requirement for manhole covers, grilles, and gratings to be flush with the pavement (NCA.1). In sharp contrast, tree surrounds (NCA.2) perform much worse, with 38.2% reported as either not covered or not flush.

### Evidence
- SRC_4007ccef1d66 | Results, p. 12 | 94.32% of stops have flush manhole covers/gratings; 38.2%

## efd50e33-9875-4550-a8a3-32819f631a73

In EPSG:3879 coordinates, the bounding-rectangle envelope area of relation 64489 is 42.70 ha (width 821.80 m by height 519.53 m, giving 426,952.75 m²), and the bounding-rectangle area of relation 76186 is 7.29 ha (width 248.21 m by height 293.83 m, giving 72,930.63 m²). These are layout bounding boxes, not actual green-space areas.

### Evidence
- SRC_022c9f4ad7d0 | nodes (osm:relation/64489) | bbox [25498818.29, 6673263.41, 25499640.09, 6673782.95]
- SRC_022c9f4ad7d0 | nodes (osm:relation/76186) | bbox [25497234.28, 6676791.85, 25497482.48, 6677085.68]

## efe36c44-78a2-492d-8182-da2d8b11fcf5

The minimum modelled time from Williams St entrance (FGS_EN1) to platform 1 is 168 seconds unrestricted (via stairs) and 330 seconds using the model without stairs (via walkways and lifts).

### Evidence
- SRC_4777e72e4288 | pathways.txt | Unrestricted route is 168 s; step-free route is 330 s

## f0432119-5362-4241-96e2-9e4f81caf9ba

No, outbound and return times differ because the network is directed. Going from platform 2 out to Station St takes 36 seconds (one-way walkway), while returning takes 162 seconds (step-free via bridge and lift).

### Evidence
- SRC_4777e72e4288 | pathways.txt | Platform 2 to Station St is 36 s; return is 162 s

## f10ceec8-2d9d-4c8d-84d6-2a6d7d9da65b

No. PVGIS 5.2 (5.2.1) remains available online alongside 5.3. It was PVGIS 5.1 that was decommissioned with access removed from both the GUI and API.

### Evidence
- SRC_bcf6d961527d | Section 2.2, page 9 | PVGIS 5.1 removed from GUI and API
- SRC_bcf6d961527d | Section 3.3, page 13 | Both PVGIS 5.2.1 and 5.3 available online

## f187afa6-914f-4bb7-9ec8-c59858e18ba0

No, you cannot determine which clients are municipal offices or map them to wards from the supplied fields. The dataset provides only anonymised client identifiers (MT_xxx) and timestamped kW power loads; it contains no building typologies, sector tags, addresses, or geographic coordinates.

### Evidence
- SRC_c895480d4a54 | column headers | fields restricted to timestamp and MT_xxx client IDs
- SRC_320634154ffe | metadata | attributes omit spatial, administrative, and building

## f1a37565-28bb-4012-b3e1-fdfdb369117f

Eastern blocks study has the higher admissible p95 height difference at 11.5560 m (compared to 10.3074 m for North quay), while North quay study has the larger raw >= 6 m qualifying area at 19,654.38 m² (compared to 15,779.44 m² for Eastern blocks).

### Evidence
- SRC_6341327af7f5 | surface.tif & SRC_d6fbb6c886a0 | Admissible p95 is 11.5560 m (Eastern blocks) vs 10.3074 m
- SRC_4d4d5999b8ba | Analysis definitions | Raw >= 6m area is 19654.38 m² (North quay) vs 15779.44 m²

## f27784c0-7359-4cbc-8975-f580db5b978e

No. A circle derived from crown diameter is a simplified planning approximation, not measured shade. The native geometries represent point stem locations with estimated canopy diameters, not sun-angled shadow polygons.

### Evidence
- SRC_19438b79f2d9 | SourceGuide.txt | Question-defined circles are hypothetical calculations

## f317182a-b479-45d6-b7e0-88ac0f5e8600

No. The register's kronendurchmesser attribute records estimated or generalized integer size classes (such as 8 m, which is the most frequent default category with 13,815 trees), rather than an independently measured physical crown survey.

### Evidence
- SRC_6d18ee871a91 | kronendurchmesser | integer class 8 m occurs in 13,815 records
- SRC_d4e2d2d292c6 | ReadingGuide.txt | cadastral crown attributes represent classification

## f3229933-8a3b-4f24-9d3c-5c1bbcac4cdc

No, you should not add Total_Heating_Energy, Heating_Energy, and Water_Systems_Energy together. Total_Heating_Energy is already the aggregate total of space heating (Heating_Energy) and domestic hot water (Water_Systems_Energy); summing all three would double-count the thermal energy consumption.

### Evidence
- SRC_89ab1f7a4441 | ReadMe sheet, row 27 | 'Total_Heating_Energy: The total annual energy usage for
- SRC_e962e3fc4df4 | line 2 | Total_Heating_Energy (13009.29) equals Heating_Energy

## f35043c9-58dd-4105-88cf-58c7bd546ed5

Across 499 recorded rows the mean is 525.29 rentals; across all 500 working dates (inserting zero for the absent hour) the mean is 524.24 rentals.

### Evidence
- SRC_9653e8986c3b | hour.csv | Hour 17 working day sum is 262,120: 499 recorded rows
- SRC_7824dbf4af25 | day.csv | 500 total working dates (524.24 inserting zero)

## f41b77bf-0b32-4e6b-af44-046948e232d3

Exactly two configurations are Pareto-optimal when minimising both Y1 and Y2: worksheet row 28 with response pair (Y1 = 6.01, Y2 = 10.94) and worksheet row 26 with response pair (Y1 = 6.07, Y2 = 10.90).

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 26 & 28 | non-dominated Pareto front consists of row 28 (6.01

## f592d5ac-d144-4de5-be9b-f897f9b74948

The scheduled end-to-end trip (trip 02-BEG--74-T2-3076) is 4,140 seconds (69 minutes: departure 23:42:00, arrival 24:51:00). Yes, its arrival falls on the following calendar date (00:51 on Sunday 8 November 2026).

### Evidence
- SRC_d06cdc5bef2e | stop_times.txt | Trip 02-BEG--74-T2-3076 departs 23:42:00, arrives

## f5bf4d23-d35d-41e5-ad96-a32ba035d284

There are 743 records with Height code 4, with Act_height values ranging from 15.0 to 19.5 m (mean 16.52 m). No, this does not support reading Height code 4 as a four-metre measurement; it denotes an ordinal height band (15 to 20 m).

### Evidence
- SRC_3670aa7c7878 | Height=4 subset | 743 records, Act_height range 15.0 to 19.5 m

## f5de2d14-45f9-4aab-92f6-aa963cbe2c0f

The last positive timestamp for MT_347 is 2014-12-18 12:45:00 (7.36 kW). No, we cannot call that a confirmed facility closure date; trailing zeros can result from meter replacement, communication loss, contract changes, or data collection cutoff.

### Evidence
- SRC_c895480d4a54 | timestamp '2014-12-18 12:45:00', MT_347 | last positive load is 7.3638 kW; all subsequent values
- SRC_320634154ffe | additional_info.summary | zeros serve as operational placeholders without reason

## f622b025-c963-4750-bd59-080f3e41a6bd

No, the single 2015 row does not provide a year of 2015 consumption. The actual first timestamp is 2011-01-01 00:15:00 and the last timestamp is 2015-01-01 00:00:00. The 2015 year label is misleading because 2015-01-01 00:00:00 marks the concluding midnight boundary of calendar year 2014.

### Evidence
- SRC_c895480d4a54 | first and last rows | line 2 is '2011-01-01 00:15:00'; line 140257 is
- SRC_320634154ffe | data.num_features | 140256 quarter-hour intervals representing 2011 to 2014

## f6242c9d-7cd8-4d83-b10a-0774d0976844

At Central Library, the Display Energy Certificate rating deteriorated from C2 in 2023 to D2 in 2025, while its electricity intensity increased by 100.73 kWh/m²/yr (rising from 158.34 kWh/m²/yr to 259.07 kWh/m²/yr, a 63.6% increase across its 2,013 m² floor area). The rating alone cannot tell us the total amount of energy used, because it is a comparative benchmark grade rather than an absolute energy total (which depends on building area and heating fuel consumption).

### Evidence
- SRC_132890ec7ad3 | Central Library | 2023 Current Rating is C2, Electricity is 158.34
- SRC_cbb06cd08102 | Central Library | 2025 Current Rating is D2, Electricity is 259.07

## f66e1f41-d46a-44e1-861e-b8002e9ebc36

The raw maximum difference is 415.25 m. Exactly 2,148 pixels fail the admissibility rule (0 ≤ diff ≤ 30 m), and the remaining p95 after filtering is 11.56 m.

### Evidence
- SRC_6341327af7f5 | surface.tif | Raw max difference is 415.25 m; 2,148 pixels outside [0
- SRC_d6fbb6c886a0 | terrain.tif | Filtered admissible height difference p95 is 11.56 m

## f6c07c4f-204b-498f-864b-52a584c1dd63

The largest recorded maximum kVA occurred in period 2008/2009, with a value of 1,897,005 kVA.

### Evidence
- SRC_2c00a653a45a | row 32 | peak maximum kVA of 1,897,005 in 2008/2009

## f6c2f79b-cab0-4b48-b1f4-885331caf0c6

The returned parcel ratios sum to 99.83% (0.97717 + 0.01440 + 0.00515 + 0.00154 = 0.99827). With a total footprint of 4,002.49 m², 0.17% or 6.93 m² is left outside.

### Evidence
- SRC_19befa46a111 | CG81TDJ17AXG | Footprint area 4,002.49 m2 in EPSG:2154
- SRC_73c107c36dd2 | CG81TDJ17AXG | plots cover ratios sum to 0.99827 (99.83%), leaving 6.93

## f7150f4c-4be0-4fdd-9a80-3ed1371bf09e

No. The supplied files lack electricity tariff schedules (rates charged per kWh across residential, commercial, and industrial customer categories), billing tier structures, and fixed monthly service charges necessary to calculate actual revenue.

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx | records physical quantities (kWh, kVA) without billing
- SRC_ef090e9a42da | SourceGuide.txt | data contain physical energy usage without financial

## f73f91fd-304f-443f-a1bb-34e790d015d5

Grouping by the five geometric features X1 to X5 yields exactly 12 distinct building templates, and each template contains exactly 64 configurations (12 × 64 = 768).

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, columns A:E | 12 unique (X1..X5) geometric shapes, each with 64

## f7fd9ad1-01d5-40ab-8432-285d4a67a741

Exactly 4,492,815 cells are labelled Tree cover in the 2021 map. No, this cannot be used as the number of trees; each cell indicates $\ge 10\%$ canopy cover within a ~71 m² grid cell, not an individual tree stem.

### Evidence
- SRC_1c7414e9a264 | Class 10 cells | 4,492,815 cells; categorical land cover, not tree stem

## f8dc0d2c-c554-4528-9993-e1fc36189b24

No, the export does not supply that as a typed NetFloorArea quantity. The requirements workbook specifies a typed IfcQuantityArea named NetFloorArea under Base Quantities, but the model export provides room area as a string/text property named 120_Pindala within a custom property set AR_Ruum.

### Evidence
- SRC_2b362a842800 | Lisa-1-UBN sheet AR_Ruum, row 12 | required NetFloorArea in Base Quantities as IfcAreaMeasure
- SRC_9d189c949620 | AR_Ruum | exported as string property 120_Pindala in AR_Ruum

## f9e5f375-f345-43f4-b72e-9c70d9980903

There are 104 distinct address IDs across 105 address rows, resulting in a postage bill of €249.60 (104 × €2.40). Deduplication saves €2.40 (1 letter saved).

### Evidence
- SRC_c49f7085fa41 | Records.json | 105 total address rows, 104 distinct address IDs; €249.60

## fa8d0b7d-6bb4-484c-8274-e10e3678c3a8

No, you cannot use Date_Releve as the planting date when Date_Plantation is blank. According to the dictionary, Date_Releve is simply 'La date de la dernière prise du DHP' (the date of the most recent field diameter measurement), which can occur decades after a mature tree was originally planted.

### Evidence
- SRC_38ac8a9325e9 | page 3, Date_relevé | 'La date de la dernière prise du DHP.'
- SRC_38ac8a9325e9 | page 3, Date_plantation | 'Date de la plantation de l’arbre, lorsque disponible.'

## fab66d3f-c69a-4a7c-968c-88f2d79ef392

No. 'Undefined' is a default unassigned schema placeholder indicating that security classification was not defined in the model, not an affirmative operational determination granting unrestricted public access.

### Evidence
- SRC_9d189c949620 | IfcSpace 3-1, 125_Turvatsoon | security zone value is 'Undefined' placeholder
- SRC_cac67f78bb13 | SourceGuide.txt | design metadata placeholders do not certify operational

## fbb9044e-eacf-45b8-b467-931f7df885af

The first scheduled departure from Nilai Sentral to KLIA2 is 04:45:00, and the last scheduled departure is 23:25:00.

### Evidence
- SRC_625739440a7f | stop_times.txt | Route N57 trip R1705003_T1 departs 04:45:00
- SRC_625739440a7f | stop_times.txt | Route N57 trip R1705003_T57 departs 23:25:00

## fc2b729f-aba4-4fc7-8a38-ade17fa97fd3

No, the extreme negative elevation (-732.61 US survey feet) is not evidence of an underground structure. The minimum elevation occurs entirely within class 7 (low noise), which consists of sensor noise artifacts, multipath reflections, or atmospheric scattering below the ground surface rather than any physical subterranean excavation.

### Evidence
- SRC_43a81f2c544c | points with min Z (-732.61 ft) | classified as class 7 (low noise)
- SRC_736da2a3bcf3 | USGS classification definitions | class 7 defines low noise below true terrain

## fc83f7cb-562a-4927-a1aa-dc6aafc52016

The nonblank postal codes appearing in the supplied address links are 59000, 59160, 59260, and 59800. The recorded commune INSEE code is 59350 (Lille).

### Evidence
- SRC_c49f7085fa41 | addresses | city_zipcode values 59000, 59160, 59260, 59800 and

## fd1d8d3c-851e-4ed2-8450-144f1d0ccf25

No, you cannot cite the PVGIS 6 section as proof that the new public service had already launched. The report describes an ongoing modernisation project approved by the ICTB in July 2024 with a target public release date of mid-2025. Although core calculation functionalities were accessible via an internal web-API running on a development server for testing, an internal developmental endpoint is not equivalent to an operational public release.

### Evidence
- SRC_bcf6d961527d | Page 20, Section 5 | Project approved in July 2024 'with the goal to release
- SRC_bcf6d961527d | Page 23, Section 6 | Web-API is running on an internal development server

## fdad4079-fa70-40d3-96af-74e2a70a3483

No, 'no missing values' simply means there are no blank, null, or NaN cells in the tabular file. Zeros are used as structural placeholders for unmetered periods before client creation and as synthetic filler during the spring daylight saving missing hour, rather than reflecting true observed zero electrical load.

### Evidence
- SRC_320634154ffe | has_missing_values & additional_info.summa | dataset has no nulls; zeros represent pre-creation
- SRC_c895480d4a54 | complete table | matrix is fully populated with numeric values including

## fddfb6e4-dae0-4c2e-baa6-3396c8ea424d

There are 1,536,061 newly tree-labelled cells and 548,425 cells that stopped being tree-labelled. Their balance (1,536,061 - 548,425 = 987,636) matches the net cell change (4,492,815 - 3,505,179 = 987,636).

### Evidence
- SRC_64eab3416b2b | Tree cover transitions | New: 1,536,061, Lost: 548,425; net balance matches

## fe1de9b3-8097-41f9-9c42-d796263f620e

It was not built in January 2024; the January 2024 timestamp (tijdstipregistratie: 2024-01-03) is the administrative database registration date of the record version in the BAG cadastre. The actual construction year is 1928, recorded in the oorspronkelijkbouwjaar attribute.

### Evidence
- SRC_535ab8cab643 | CityObjects NL.IMBAG.Pand.0503100000004563 | oorspronkelijkbouwjaar=1928

## fe8da8d5-69d4-4083-8393-fba82b976649

trees were planted from 2020 through 2025 inclusive, representing 4.75% of the 1,200 records with known planting years across both layers.

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg | Park trees planted 2020-2025
- SRC_9ca54b6f58c8 | strassenbaeume.gpkg | Street trees planted 2020-2025

## fed2222d-b0c1-48e5-848a-475ab4457404

Exactly 87,139 inventory entries have no planting year (NaN). No, an unknown planting year does not mean newly planted trees; historical records simply were not documented.

### Evidence
- SRC_2af3e1e5670c | inventory.geojson | 87,139 features have null pflanzjahr
- SRC_d4e2d2d292c6 | ReadingGuide.txt | Null values preserved as unrecorded historical dates

## fed8e8e3-8121-471d-8eb7-3cdfbf2c979f

Civic Offices has ID 935 in the 2022 snapshot, ID 852 in the 2023 snapshot, and ID 935 in the 2025 snapshot. Joining on the ID column is flawed because ID is an arbitrary, unstable export identifier that changes between annual publishing snapshots rather than a permanent entity primary key. Tables must be joined on the stable building name or SEAI premises reference.

### Evidence
- SRC_7001d790487c | Civic Offices | 2022 ID is 935
- SRC_132890ec7ad3 | Civic Offices | 2023 ID is 852, while 2025 ID is 935 in SRC_cbb06cd08102

## ff20fcab-3ff6-460c-a58d-88f853131a59

Combining the 50 m² or less (1,709,135 homes at 6,235.3 kWh) and 51–100 m² (9,816,053 homes at 9,634.2 kWh) bands yields a weighted mean of 9,130.2 kWh across 11,525,188 homes.

### Evidence
- SRC_ca354360133e | Table_1a and Table_1b, row 2024 | Counts: 1,709,135 and 9,816,053 (total = 11,525,188)
- SRC_ca354360133e | Table_1b, row 2024 | Weighted mean: 9,130.15 kWh

## ff512123-f4eb-4a1b-bd56-6c3a4d001742

The file declares schema IFC2X3, length unit millimetres (.MILLI. .METRE.), and area unit square metres (.SQUARE_METRE.). No, area values should not be converted from square millimetres; the project explicitly defines square metres directly as its declared area unit.

### Evidence
- SRC_9d189c949620 | FILE_SCHEMA & #52 IFCUNITASSIGNMENT | IFC2X3, length: millimetre (#13), area: square metre (#14)

## ff5faa73-fa03-42b8-bab8-a3e7ed94cdc8

The shortlisted simulation to inspect first for the lowest Energy_Use_Intensity is CSV line 6944, with a reported EUI of 11.15 kWh/m² (specifically 11.1542 kWh/m²).

### Evidence
- SRC_e962e3fc4df4 | shortlist sorted ascending | lowest EUI is at CSV line 6944 (data row 6943) with EUI
- SRC_89ab1f7a4441 | ReadMe sheet, row 31 | Energy_Use_Intensity definition

## ffb2961c-a827-4658-9eda-729a96df4e2e

The geometric area of the excluded hole is 2,366.19 m². Filling it overstates the ≥6 m raster result by 2.69 m² (43 extra qualifying pixels).

### Evidence
- SRC_157f7bbe36d1 | StudyAreas.geojson | Eastern blocks interior hole area is 2,366.19 m2
- SRC_6341327af7f5 | surface.tif | Filling hole adds 43 pixels >= 6 m, overstating by 2.69 m2

## ffb8fe3f-a83d-4243-bc17-19e06adb1ca9

No. GTFS Schedule provides a static planned timetable of scheduled operations; it does not track real-time vehicle arrivals, delays, lift outages, or live operational status.

### Evidence
- SRC_acc30d17ad8d | ReadingGuide.txt | Model routes are not physical-accessibility or real-time

## ffcb628e-fb8e-4c6b-bde3-06702144b19f

The 285 IfcSpace entities are divided across Pset_SpaceCommon.Category as follows: 260 in 'Residential and Recreation', 13 in 'Communication & Access', 5 in 'Office', 4 in 'Other Usage', and 3 in 'Technical Equipment'.

### Evidence
- SRC_9d189c949620 | IfcSpace, Pset_SpaceCommon.Category | Residential: 260, Communication & Access: 13, Office: 5
