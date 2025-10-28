
# Generate realistic conversion ratios based on the research for the Mars Recycling System

conversion_data = {
    "Machine": [
        "Refabricator (3D Printing Filament)",
        "FACM (Metal Ingot Casting)",
        "OSCAR (Syngas Production)",
        "HMC (Habitat Tiles)"
    ],
    "Input Materials": [
        "Plastic",
        "Metals (Aluminum, Steel)",
        "Plastic + Fabric",
        "Plastic + Fabric"
    ],
    "Output Product": [
        "3D Printing Filament",
        "Metal Ingots",
        "Syngas (CO, H2, CH4) + Char",
        "Radiation-resistant Tiles"
    ],
    "Conversion Ratio": [
        "1 kg plastic → 0.85 kg filament",
        "1 kg metal → 0.92 kg ingot",
        "1 kg waste → 0.75 kg syngas + 0.20 kg char",
        "1 kg waste → 0.80 kg tiles"
    ],
    "Process Efficiency": [
        "85%",
        "92%",
        "75% gas + 20% char",
        "80%"
    ],
    "Notes": [
        "Based on Refabricator recycling data; ~15% loss from impurities",
        "Based on ingot casting yield; ~8% loss to oxidation/dross",
        "Based on pyrolysis research; remaining 5% residue",
        "Compression/molding process; ~20% loss to densification"
    ]
}

import pandas as pd
import json

# Create DataFrame
df = pd.DataFrame(conversion_data)

# Display the data
print("=" * 100)
print("MARS RECYCLING SYSTEM - CONVERSION RATIOS")
print("=" * 100)
print(df.to_string(index=False))
print("\n")

# Additional technical specifications
print("=" * 100)
print("ADDITIONAL TECHNICAL SPECIFICATIONS")
print("=" * 100)

specs = {
    "Refabricator": {
        "Operating Temperature": "180-220°C",
        "Processing Time": "2-4 hours per kg",
        "Output Quality": "99.8% purity (research-grade filament)",
        "Tools Printable": "Cups, utensils, tools, spare parts",
        "Recycling Cycles": "Up to 5 cycles before degradation"
    },
    "FACM": {
        "Operating Temperature": "660-1500°C (Al: 660°C, Steel: 1370-1500°C)",
        "Processing Time": "1-3 hours per batch",
        "Output Quality": "Industrial-grade ingots",
        "Tools Forgeable": "Wrenches, frames, structural components",
        "Ingot Sizes": "0.5-5 kg bars"
    },
    "OSCAR": {
        "Operating Temperature": "300-900°C",
        "Processing Time": "30-60 minutes",
        "Output Composition": "CO (40%), H2 (30%), CH4 (20%), CO2 (10%)",
        "Syngas Heating Value": "25-45 MJ/kg",
        "Applications": "Fuel, chemical synthesis, propellant"
    },
    "HMC": {
        "Operating Temperature": "200-250°C",
        "Processing Time": "3-6 hours per batch",
        "Output Dimensions": "30x30x3 cm tiles",
        "Radiation Shielding": "20-30% improvement over standard plastic",
        "Compression Ratio": "3:1 volume reduction"
    }
}

for machine, details in specs.items():
    print(f"\n{machine}:")
    for key, value in details.items():
        print(f"  • {key}: {value}")

print("\n" + "=" * 100)

# Save conversion data to JSON for the app
json_data = {
    "conversionRatios": {
        "refabricator": {
            "input": "plastic",
            "output": "filament",
            "ratio": 0.85,
            "description": "Converts plastic into 3D printing filament"
        },
        "facm": {
            "input": "metal",
            "output": "ingot",
            "ratio": 0.92,
            "description": "Melts and casts metal into ingots"
        },
        "oscar": {
            "input": "plastic_fabric",
            "output": "syngas",
            "ratio": 0.75,
            "char_ratio": 0.20,
            "description": "Converts organic materials to syngas and char"
        },
        "hmc": {
            "input": "plastic_fabric",
            "output": "tiles",
            "ratio": 0.80,
            "description": "Creates radiation-resistant habitat tiles"
        }
    },
    "trashTypes": {
        "plastic": {"color": "#FF6B35", "icon": "bottle"},
        "fabric": {"color": "#4ECDC4", "icon": "tshirt"},
        "metal": {"color": "#95A5A6", "icon": "bolt"}
    },
    "initialTrashAmounts": {
        "plastic": {"min": 10, "max": 50},
        "fabric": {"min": 5, "max": 30},
        "metal": {"min": 8, "max": 40}
    }
}

print("\nJSON Configuration for App Development:")
print(json.dumps(json_data, indent=2))
