// ==============================================================================
// HP 245 G8 - Bumper Exosquelette de Renfort Charnière (Hinge Stress Reliever)
// Empêche l'arrachement des colonnettes de charnières en acier
// ==============================================================================

$fn = 35;

bracket_w = 42.0; // Largeur de couverture d'angle (mm)
bracket_d = 36.0; // Profondeur (mm)
bracket_h = 16.5; // Hauteur pour coiffer Cover C et D
wall_t    = 2.8;  // Épaisseur de renfort structurel

module hinge_bracket_left() {
    difference() {
        // Enveloppe d'angle
        cube([bracket_w, bracket_d, bracket_h]);
        
        // Empreinte négative de l'angle du PC portable
        translate([wall_t, wall_t, wall_t])
            cube([bracket_w - wall_t + 1, bracket_d - wall_t + 1, bracket_h]);
            
        // Découpe de passage pour la rotation de la charnière LCD
        translate([bracket_w - 18, -1, 4])
            cube([20, wall_t + 2, bracket_h]);
            
        // Trous de fixation boulon traversant M3
        translate([15, 18, -1])
            cylinder(d=3.4, h=bracket_h + 2);
    }
}

// Rendu du renfort gauche
hinge_bracket_left();
