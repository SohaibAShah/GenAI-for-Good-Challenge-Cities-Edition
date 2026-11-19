#!/usr/bin/env python3
import pandas as pd

df = pd.read_csv("sources/SRC_e461db035eba__routes.txt", dtype=str)
print("Total routes:", len(df))
print(df[['route_id', 'route_short_name', 'route_type']])
