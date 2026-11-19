import math

p_x = 25498657.802126344
p_y = 6674578.071198568

# Building centre
b_x = 25498468.916
b_y = 6675083.217

dist_b = math.sqrt((p_x - b_x)**2 + (p_y - b_y)**2)

# OSM address node centre
a_x = 25498461.416019853
a_y = 6675075.061274647

dist_a = math.sqrt((p_x - a_x)**2 + (p_y - a_y)**2)

print(f"Distance to Building BID_d3926519-85df-4b0f-9382-b717628195bb: {dist_b:.2f} m -> {dist_b:.1f} m")
print(f"Distance to OSM Node osm:node/401231827: {dist_a:.2f} m -> {dist_a:.1f} m")
