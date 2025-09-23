
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from Test_placement_solver_ver2 import BOARD_DIMS, PROXIMITY_RADIUS, KEEPOUT_ZONE_DIMS

def _get_center(comp):
    """Calculates the center coordinates of a component."""
    return (comp['x'] + comp['w'] / 2, comp['y'] + comp['h'] / 2)

def plot_and_save_placement(placement, filename="placement.png"):
    """
    Generates a matplotlib plot to visualize the component placement and saves it to a file.
    """
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_xlim(0, BOARD_DIMS[0])
    ax.set_ylim(0, BOARD_DIMS[1])
    ax.set_xticks(range(0, BOARD_DIMS[0] + 1, 5))
    ax.set_yticks(range(0, BOARD_DIMS[1] + 1, 5))
    ax.grid(True, linestyle='--', color='gray', alpha=0.5)
    ax.set_aspect('equal', adjustable='box')
    ax.invert_yaxis()
    ax.set_title("PCB Component Placement Solution")
    
    colors = {'USB_CONNECTOR': '#e74c3c', 'MICROCONTROLLER': '#3498db', 'CRYSTAL': '#f39c12',
              'MIKROBUS_CONNECTOR_1': '#9b59b6', 'MIKROBUS_CONNECTOR_2': '#8e44ad'}
    labels = {'USB_CONNECTOR': 'USB', 'MICROCONTROLLER': 'μC', 'CRYSTAL': 'XTAL',
              'MIKROBUS_CONNECTOR_1': 'MB1', 'MIKROBUS_CONNECTOR_2': 'MB2'}

    for name, comp in placement.items():
        rect = patches.Rectangle((comp['x'], comp['y']), comp['w'], comp['h'],
                                 linewidth=1, edgecolor='black', facecolor=colors[name])
        ax.add_patch(rect)
        ax.text(comp['x'] + comp['w'] / 2, comp['y'] + comp['h'] / 2, labels[name],
                color='white', ha='center', va='center', fontweight='bold')
    
    uc_center = _get_center(placement['MICROCONTROLLER'])
    circle = patches.Circle(uc_center, PROXIMITY_RADIUS, fill=True, color='#f39c12', alpha=0.1,
                            linestyle='--', lw=2)
    ax.add_patch(circle)
    
    usb = placement['USB_CONNECTOR']
    zone_w, zone_h_inward = KEEPOUT_ZONE_DIMS
    usb_cx, usb_cy = _get_center(usb)
    if usb['y'] == 0: zone_props = {'xy': (usb_cx-zone_w/2, 0), 'w': zone_w, 'h': zone_h_inward}
    elif usb['y']+usb['h']==BOARD_DIMS[1]: zone_props = {'xy': (usb_cx-zone_w/2, BOARD_DIMS[1]-zone_h_inward), 'w': zone_w, 'h': zone_h_inward}
    elif usb['x'] == 0: zone_props = {'xy': (0, usb_cy-zone_w/2), 'w': zone_h_inward, 'h': zone_w}
    else: zone_props = {'xy': (BOARD_DIMS[0]-zone_h_inward, usb_cy-zone_w/2), 'w': zone_h_inward, 'h': zone_w}
    keepout = patches.Rectangle(zone_props['xy'], zone_props['w'], zone_props['h'], fill=True, color='#e74c3c', alpha=0.15, linestyle='--', lw=2)
    ax.add_patch(keepout)
    
    xtal_center = _get_center(placement['CRYSTAL'])
    
    plt.savefig(filename)
    print(f"\nPlot saved to {filename}")
