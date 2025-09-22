import time
import itertools
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from Test_placement_solver_ver2 import validate_placement, score_placement, BOARD_DIMS, PROXIMITY_RADIUS, KEEPOUT_ZONE_DIMS

# ---------------- Utility functions ---------------- #
def _center(comp):
    return (comp['x'] + comp['w']/2, comp['y'] + comp['h']/2)

def _overlaps(comp_a, comp_b):
    return not (comp_a['x'] + comp_a['w'] <= comp_b['x'] or
                comp_b['x'] + comp_b['w'] <= comp_a['x'] or
                comp_a['y'] + comp_a['h'] <= comp_b['y'] or
                comp_b['y'] + comp_b['h'] <= comp_a['y'])

def _is_within_board(comp):
    return (0 <= comp['x'] and 0 <= comp['y'] and
            comp['x'] + comp['w'] <= BOARD_DIMS[0] and
            comp['y'] + comp['h'] <= BOARD_DIMS[1])

def _distance(c1, c2):
    return ((c1[0]-c2[0])**2 + (c1[1]-c2[1])**2)**0.5

def _center_of_mass(placement):
    xs, ys, total = 0, 0, 0
    for comp in placement.values():
        cx, cy = _center(comp)
        area = comp['w'] * comp['h']
        xs += cx * area
        ys += cy * area
        total += area
    return (xs/total, ys/total)

# ---------------- Solver ---------------- #
def solve():
    placement = {}

    # 1. Place USB connector (scan edges)
    usb_w, usb_h = 5, 5
    usb_positions = []
    for edge in ["top", "bottom", "left", "right"]:
        if edge == "bottom":
            for x in range(0, BOARD_DIMS[0]-usb_w+1):
                usb_positions.append({'x': x, 'y': BOARD_DIMS[1]-usb_h, 'w': usb_w, 'h': usb_h})
        elif edge == "top":
            for x in range(0, BOARD_DIMS[0]-usb_w+1):
                usb_positions.append({'x': x, 'y': 0, 'w': usb_w, 'h': usb_h})
        elif edge == "left":
            for y in range(0, BOARD_DIMS[1]-usb_h+1):
                usb_positions.append({'x': 0, 'y': y, 'w': usb_w, 'h': usb_h})
        elif edge == "right":
            for y in range(0, BOARD_DIMS[1]-usb_h+1):
                usb_positions.append({'x': BOARD_DIMS[0]-usb_w, 'y': y, 'w': usb_w, 'h': usb_h})
    # Pick USB closest to board center
    board_center = (BOARD_DIMS[0]/2, BOARD_DIMS[1]/2)
    placement['USB_CONNECTOR'] = min(usb_positions, key=lambda c: _distance(_center(c), board_center))

    # 2. Place MCU at a spot that best balances the USB
    uc_w, uc_h = 5, 5
    best_uc = None
    best_com_dist = float("inf")
    for x in range(0, BOARD_DIMS[0]-uc_w+1):
        for y in range(0, BOARD_DIMS[1]-uc_h+1):
            uc = {'x': x, 'y': y, 'w': uc_w, 'h': uc_h}
            if not any(_overlaps(uc, c) for c in placement.values()):
                # Calculate CoM for this pair
                temp_placement = placement.copy()
                temp_placement['MICROCONTROLLER'] = uc
                com = _center_of_mass(temp_placement)
                dist = _distance(com, board_center)
                if dist < best_com_dist:
                    best_uc, best_com_dist = uc, dist
    placement['MICROCONTROLLER'] = best_uc

    # 3. Place Crystal to further improve balance
    xtal_w, xtal_h = 5, 5
    uc_center = _center(placement['MICROCONTROLLER'])
    best_xtal = None
    best_com_dist = float("inf")
    for x in range(0, BOARD_DIMS[0]-xtal_w+1):
        for y in range(0, BOARD_DIMS[1]-xtal_h+1):
            xtal = {'x': x, 'y': y, 'w': xtal_w, 'h': xtal_h}
            if not any(_overlaps(xtal, c) for c in placement.values()):
                if _distance(_center(xtal), uc_center) <= PROXIMITY_RADIUS:
                    temp_placement = placement.copy()
                    temp_placement['CRYSTAL'] = xtal
                    com = _center_of_mass(temp_placement)
                    dist = _distance(com, board_center)
                    if dist < best_com_dist:
                        best_xtal, best_com_dist = xtal, dist
    placement['CRYSTAL'] = best_xtal

    # 4. Place MikroBUS connectors by searching for the best balanced position
    mb_w, mb_h = 5, 15
    best_mb1, best_mb2 = None, None
    best_com_dist = float("inf")

    # Iterate through all possible y-positions for the left-right orientation
    for y_offset in range(0, BOARD_DIMS[1] - mb_h + 1):
        mb1 = {'x': 0, 'y': y_offset, 'w': mb_w, 'h': mb_h}
        mb2 = {'x': BOARD_DIMS[0] - mb_w, 'y': y_offset, 'w': mb_w, 'h': mb_h}
        
        # Check for overlaps with the three components already placed
        if not any(_overlaps(mb1, c) or _overlaps(mb2, c) for c in placement.values()):
            temp_placement = placement.copy()
            temp_placement['MIKROBUS_CONNECTOR_1'] = mb1
            temp_placement['MIKROBUS_CONNECTOR_2'] = mb2
            com = _center_of_mass(temp_placement)
            dist = _distance(com, board_center)
            
            if dist < best_com_dist:
                best_com_dist = dist
                best_mb1, best_mb2 = mb1, mb2

    placement['MIKROBUS_CONNECTOR_1'] = best_mb1
    placement['MIKROBUS_CONNECTOR_2'] = best_mb2

    return placement

# ---------------- Main ---------------- #
if __name__ == '__main__':
    start_time = time.perf_counter()
    final_placement = solve()
    end_time = time.perf_counter()

    print(f"Solver finished in: {end_time - start_time:.6f} seconds")

    is_valid = validate_placement(final_placement)
    if is_valid:
        print("\nThis placement is fully valid.")
        score_placement(final_placement)
    else:
        print("\nThis placement is INVALID.")
