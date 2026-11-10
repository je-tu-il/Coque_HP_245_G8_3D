// ==============================================================================
// HP 245 G8 / TPN-I130 / TPN-I135 - Coque Inférieure Renforcée (Cover D)
// Rétro-ingénierie & Modélisation Paramétrique OpenSCAD
// ==============================================================================

$fn = 40;

// Dimensions nominales châssis HP 245 G8 (14 pouces)
chassis_w = 324.0;  // Largeur X (mm)
chassis_d = 225.0;  // Profondeur Y (mm)
chassis_h = 17.9;   // Hauteur totale Z (mm)
shell_h   = 10.5;   // Hauteur du bac inférieur Cover D (mm)

// Paramètres de fabrication additive (FDM)
wall_t    = 2.2;    // Épaisseur de paroi renforcée (vs 1.2mm injecté d'origine)
corner_r  = 8.0;    // Rayon des congés d'angles
offset_xy = 0.35;   // Tolérance de jeu fonctionnel / retrait polymère (PETG/ABS)

// Bossages pour inserts filetés laiton thermofusibles M2.5
insert_hole_dia = 3.6; // Diamètre perçage pour insert M2.5 x 5mm
insert_boss_dia = 6.2; // Diamètre extérieur du bossage de renfort

module rounded_box(w, d, h, r) {
    hull() {
        translate([r, r, 0]) cylinder(r=r, h=h);
        translate([w-r, r, 0]) cylinder(r=r, h=h);
        translate([r, d-r, 0]) cylinder(r=r, h=h);
        translate([w-r, d-r, 0]) cylinder(r=r, h=h);
    }
}

module port_cutouts() {
    // Flanc droit (X = chassis_w)
    // 1. Prise d'alimentation DC 4.5mm (Y = 25mm)
    translate([chassis_w - wall_t - 2, 22, 3])
        cube([wall_t + 4, 8, 7]);
        
    // 2. Port Ethernet RJ45 (Y = 40mm)
    translate([chassis_w - wall_t - 2, 38, 2])
        cube([wall_t + 4, 16.5, 7.5]);
        
    // 3. Port HDMI 1.4b (Y = 65mm)
    translate([chassis_w - wall_t - 2, 65, 2.5])
        cube([wall_t + 4, 15.5, 6.5]);
        
    // 4. Double USB 3.0 Type-A (Y = 90mm & 110mm)
    translate([chassis_w - wall_t - 2, 90, 2.5])
        cube([wall_t + 4, 14.5, 6.5]);
    translate([chassis_w - wall_t - 2, 110, 2.5])
        cube([wall_t + 4, 14.5, 6.5]);
        
    // 5. Jack audio combo 3.5mm (Y = 135mm)
    translate([chassis_w - wall_t - 2, 135, 3])
        cube([wall_t + 4, 6.5, 6]);

    // Flanc gauche (X = 0)
    // 1. Lecteur de carte SD (Y = 45mm)
    translate([-2, 45, 3])
        cube([wall_t + 4, 25, 3.5]);
        
    // 2. Port USB 3.0 Type-C (Y = 80mm)
    translate([-2, 80, 3])
        cube([wall_t + 4, 10.5, 4.5]);
}

module ventilation_grill() {
    // Grille d'admission ventilateur radial AMD (Zone X: 50-130mm, Y: 140-190mm)
    translate([65, 145, -1]) {
        for (gx = [0 : 7 : 70]) {
            for (gy = [0 : 8 : 40]) {
                translate([gx + (gy%16==0 ? 3.5 : 0), gy, 0])
                    cylinder(r=2.5, h=wall_t + 2, $fn=6); // Alvéoles hexagonales nid d'abeille
            }
        }
    }
}

module screw_bossage(bx, by) {
    translate([bx, by, wall_t]) {
        difference() {
            cylinder(d=insert_boss_dia, h=shell_h - wall_t);
            translate([0, 0, 1])
                cylinder(d=insert_hole_dia, h=shell_h);
        }
    }
}

module hp_245_g8_bottom_shell() {
    difference() {
        // Coque externe
        rounded_box(chassis_w, chassis_d, shell_h, corner_r);
        
        // Évidement interne (épaisseur wall_t)
        translate([wall_t, wall_t, wall_t])
            rounded_box(chassis_w - 2*wall_t, chassis_d - 2*wall_t, shell_h + 1, corner_r - wall_t);
            
        // Découpes des connecteurs I/O
        port_cutouts();
        
        // Grille de ventilation
        ventilation_grill();
    }
    
    // Piliers de visserie renforcés pour inserts M2.5 (positions OEM clés)
    screw_bossage(18, 18);
    screw_bossage(chassis_w - 18, 18);
    screw_bossage(18, chassis_d - 22);
    screw_bossage(chassis_w - 18, chassis_d - 22);
    screw_bossage(chassis_w / 2, 35);
    screw_bossage(chassis_w / 2, chassis_d - 35);
}

// Rendu principal
hp_245_g8_bottom_shell();
