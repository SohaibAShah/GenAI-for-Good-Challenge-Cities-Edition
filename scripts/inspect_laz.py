import struct
from PIL import Image
import numpy as np

# Read LAZ binary header
try:
    with open("sources/SRC_f0fbee606ae6__survey.laz", "rb") as f:
        header_bytes = f.read(375)
        magic = header_bytes[:4]
        print(f"Magic: {magic}")
        # version
        v_maj = header_bytes[24]
        v_min = header_bytes[25]
        print(f"Version: {v_maj}.{v_min}")
        # number of point records at offset 107 (uint32)
        pt_cnt = struct.unpack("<I", header_bytes[107:111])[0]
        # min/max x,y,z at offset 179: 6 doubles (max_x, min_x, max_y, min_y, max_z, min_z)
        max_x, min_x, max_y, min_y, max_z, min_z = struct.unpack("<6d", header_bytes[179:227])
        print(f"Declared point records: {pt_cnt:,}")
        print(f"X: [{min_x:.2f}, {max_x:.2f}], Y: [{min_y:.2f}, {max_y:.2f}], Z: [{min_z:.2f}, {max_z:.2f}]")
except Exception as e:
    print(f"LAZ binary error: {e}")

# Check DSM vs DTM
try:
    dsm = Image.open("sources/SRC_6341327af7f5__surface.tif")
    dtm = Image.open("sources/SRC_d6fbb6c886a0__terrain.tif")
    dsm_arr = np.array(dsm, dtype=np.float64)
    dtm_arr = np.array(dtm, dtype=np.float64)
    print(f"DSM shape: {dsm_arr.shape}, DTM shape: {dtm_arr.shape}")
    
    print(f"DSM min: {np.nanmin(dsm_arr)}, max: {np.nanmax(dsm_arr)}")
    print(f"DTM min: {np.nanmin(dtm_arr)}, max: {np.nanmax(dtm_arr)}")
    
    # Check what nodata value is (usually -9999 or -3.4e38)
    valid_mask = (~np.isnan(dsm_arr)) & (~np.isnan(dtm_arr)) & (dsm_arr > -1000) & (dtm_arr > -1000)
    print(f"Valid paired pixels: {np.sum(valid_mask):,}")
    diff = dsm_arr[valid_mask] - dtm_arr[valid_mask]
    neg_diff = np.sum(diff < 0)
    pct_neg = (neg_diff / len(diff)) * 100.0
    print(f"Negative DSM-DTM pixels: {neg_diff:,} ({pct_neg:.2f}%)")
except Exception as e:
    print(f"TIF error: {e}")

