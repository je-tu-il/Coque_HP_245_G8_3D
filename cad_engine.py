# -*- coding: utf-8 -*-
"""
Coque HP 245 G8 3D - Engineering & Parametric CAD Engine
Calculs de cotes, tolérances d'impression, inserts thermofusibles et génération OpenSCAD.
"""
import math

# Spécifications géométriques nominales du châssis HP 245 G8 (Plateforme TPN-I130 / TPN-I135)
CHASSIS_SPECS = {
    "model": "HP 245 G8 (et compatibles HP 240 G8, HP 246 G8, HP 14-CF, 14-DK, 14-DF, 14s)",
    "screen_size_inch": 14.0,
    "dimensions_mm": {"width": 324.0, "depth": 225.0, "height": 17.9},
    "shell_d_height_mm": 10.5,
    "oem_parts": {
        "cover_a_lcd_back": "L24467-001, L24469-001, M23372-001",
        "cover_b_bezel": "M99758-001, L24473-001",
        "cover_c_palmrest": "M23367-001, 6070B1751305",
        "cover_d_bottom": "L24478-001, L24475-001, 6070B1306701"
    },
    "io_ports": [
        {"side": "right", "name": "Alimentation DC 4.5mm", "pos_y": 25, "width": 8.0, "height": 7.0},
        {"side": "right", "name": "Ethernet RJ-45", "pos_y": 40, "width": 16.5, "height": 7.5},
        {"side": "right", "name": "HDMI 1.4b", "pos_y": 65, "width": 15.5, "height": 6.5},
        {"side": "right", "name": "USB 3.0 Type-A #1", "pos_y": 90, "width": 14.5, "height": 6.5},
        {"side": "right", "name": "USB 3.0 Type-A #2", "pos_y": 110, "width": 14.5, "height": 6.5},
        {"side": "right", "name": "Jack audio combo 3.5mm", "pos_y": 135, "width": 6.5, "height": 6.0},
        {"side": "left", "name": "Lecteur carte SD", "pos_y": 45, "width": 25.0, "height": 3.5},
        {"side": "left", "name": "USB 3.0 Type-C", "pos_y": 80, "width": 10.5, "height": 4.5}
    ]
}

# Propriétés des matériaux recommandés pour châssis PC (résistance thermique AMD 55-70°C)
MATERIALS = {
    "PETG": {
        "tg_celsius": 80,
        "thermal_shrinkage_pct": 0.25,
        "recommended_nozzle_temp": 235,
        "recommended_bed_temp": 80,
        "suitability": "Excellente (idéal rigidité / résistance thermique modérée)",
        "recommended_clearance_mm": 0.35
    },
    "ABS": {
        "tg_celsius": 105,
        "thermal_shrinkage_pct": 0.70,
        "recommended_nozzle_temp": 250,
        "recommended_bed_temp": 100,
        "suitability": "Maximale (identique matériau d'origine PC-ABS, caisson fermé requis)",
        "recommended_clearance_mm": 0.60
    },
    "ASA": {
        "tg_celsius": 100,
        "thermal_shrinkage_pct": 0.55,
        "recommended_nozzle_temp": 250,
        "recommended_bed_temp": 95,
        "suitability": "Excellente (résistance UV et chocs)",
        "recommended_clearance_mm": 0.50
    },
    "PLA_PRO": {
        "tg_celsius": 58,
        "thermal_shrinkage_pct": 0.15,
        "recommended_nozzle_temp": 210,
        "recommended_bed_temp": 60,
        "suitability": "Déconseillée (fluage thermique près du caloduc CPU à 60°C)",
        "recommended_clearance_mm": 0.25
    }
}

# Dimensions des inserts filetés laiton montés par thermofusion
INSERT_SPECS = {
    "M2.0": {"hole_dia": 3.1, "hole_depth": 4.0, "boss_dia": 5.0},
    "M2.5": {"hole_dia": 3.6, "hole_depth": 5.5, "boss_dia": 6.2}, # Vis OEM HP standard
    "M3.0": {"hole_dia": 4.5, "hole_depth": 6.0, "boss_dia": 7.5}
}

def calculate_adjusted_dimensions(material="PETG", wall_thickness_mm=2.2):
    """Calcule les dimensions avec compensation de retrait volumique thermique"""
    mat = MATERIALS.get(material, MATERIALS["PETG"])
    shrinkage = mat["thermal_shrinkage_pct"] / 100.0
    clearance = mat["recommended_clearance_mm"]

    adj_w = round(CHASSIS_SPECS["dimensions_mm"]["width"] * (1.0 + shrinkage) + (2 * clearance), 2)
    adj_d = round(CHASSIS_SPECS["dimensions_mm"]["depth"] * (1.0 + shrinkage) + (2 * clearance), 2)
    adj_h = round(CHASSIS_SPECS["shell_d_height_mm"] * (1.0 + shrinkage) + wall_thickness_mm, 2)

    return {
        "material": material,
        "wall_thickness_mm": wall_thickness_mm,
        "nominal_mm": CHASSIS_SPECS["dimensions_mm"],
        "adjusted_mm": {"width": adj_w, "depth": adj_d, "height": adj_h},
        "clearance_applied_mm": clearance,
        "thermal_rating_tg": f"{mat['tg_celsius']}°C",
        "suitability": mat["suitability"]
    }

def calculate_ventilation_surface(holes_count=55, hole_radius_mm=2.5):
    """Vérifie que la surface d'admission d'air est conforme aux besoins de refroidissement AMD"""
    area_per_hole = math.pi * (hole_radius_mm ** 2)
    total_area_mm2 = holes_count * area_per_hole
    recommended_min_mm2 = 1000.0

    return {
        "holes_count": holes_count,
        "hole_radius_mm": hole_radius_mm,
        "total_intake_area_mm2": round(total_area_mm2, 1),
        "meets_thermal_specs": total_area_mm2 >= recommended_min_mm2,
        "cooling_headroom_pct": round(((total_area_mm2 - recommended_min_mm2) / recommended_min_mm2) * 100.0, 1)
    }

def generate_slicer_profile(material="PETG"):
    """Génère les réglages de découpe FDM optimisés pour le châssis"""
    mat = MATERIALS.get(material, MATERIALS["PETG"])
    return {
        "material": material,
        "layer_height_mm": 0.20,
        "first_layer_height_mm": 0.24,
        "perimeters_count": 5, # Essentiel pour résistance aux chocs et taraudage
        "top_solid_layers": 5,
        "bottom_solid_layers": 4,
        "infill_density_pct": 45,
        "infill_pattern": "gyroid", # Distribution isotrope des contraintes
        "nozzle_temp_celsius": mat["recommended_nozzle_temp"],
        "bed_temp_celsius": mat["recommended_bed_temp"],
        "cooling_fan_speed_pct": 35 if material == "PETG" else 0,
        "print_orientation": "À plat, face externe contre le plateau texturé PEI",
        "brass_inserts": INSERT_SPECS["M2.5"]
    }
