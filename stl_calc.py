import os
from pathlib import Path
from stl import mesh

# SLS Nylon 11 (PA11) density (~1.01 g/cm³) and RIT pricing ($0.10/g)
DENSITY_G_CM3 = 1.01
COST_PER_GRAM = 0.10
# Cost of a liver on the RIT black market per the internet
COST_OF_A_LIVER_ON_THE_RIT_BLACK_MARKET = 100000

def calculate_stl_volumes():
    # Find all .stl / .STL files in STL directory
    stl_files = sorted(Path('./stl').glob('*.[sS][tT][lL]'))

    if not stl_files:
        print("No STL files found in stl directory (/path/to/current/directory/stl).")
        return

    print(f"Found {len(stl_files)} STL file(s) [Material: PA11 Nylon]:\n")
    header = f"{'Filename':<40} | {'Volume (cm³)':<12} | {'Weight (g)':<12} | {'Cost ($)':<10} | {'Percent of liver to sell (%)'}"
    print(header)
    print("-" * len(header))

    total_volume_cm3 = 0.0

    for file_path in stl_files:
        try:
            # get_mass_properties returns (volume_mm3, center_of_gravity, inertia)
            loaded_mesh = mesh.Mesh.from_file(str(file_path))
            vol_mm3, _, _ = loaded_mesh.get_mass_properties()
            # ensure volume is positive if there negative faces
            vol_mm3 = abs(vol_mm3)

            # Convert mm³ to cm³
            vol_cm3 = vol_mm3 / 1000.0
            weight_g = vol_cm3 * DENSITY_G_CM3
            cost = weight_g * COST_PER_GRAM
            liver = (cost / COST_OF_A_LIVER_ON_THE_RIT_BLACK_MARKET) * 100
            total_volume_cm3 += vol_cm3

            print(f"{file_path.name[:40]:<40} | {vol_cm3:>12.2f} | {weight_g:>12.2f} | ${cost:>9.2f} | {liver:>27.4f}%")
        except Exception as e:
            print(f"{file_path.name[:40]:<40} | Error: {e}")

    # Final tallies
    total_weight_g = total_volume_cm3 * DENSITY_G_CM3
    total_cost = total_weight_g * COST_PER_GRAM
    total_liver = (total_cost / COST_OF_A_LIVER_ON_THE_RIT_BLACK_MARKET) * 100

    print("-" * len(header))
    print(f"{'TOTAL:':<40} | {total_volume_cm3:>12.2f} | {total_weight_g:>12.2f} | ${total_cost:>9.2f} | {total_liver:>27.4}%")

if __name__ == "__main__":
    calculate_stl_volumes()