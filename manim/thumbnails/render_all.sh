#!/usr/bin/env bash
# Render every thumbnail and copy it next to the videos (../../thumbnails/<video-name>.png)
set -e
cd "$(dirname "$0")"
M=${MANIM:-manim}
OUT=../../thumbnails
mkdir -p "$OUT"
while read -r scene cfg name; do
  [ -z "$scene" ] && continue
  $M -s --config_file "$cfg" thumbnails.py "$scene" > /dev/null 2>&1 || { echo "FAILED $scene"; continue; }
  cp "media/images/thumbnails/${scene}_ManimCE_v0.22.1.png" "$OUT/$name.png"
  echo "ok $name"
done <<'LIST'
ThumbAlloy landscape.cfg 2026-12-10_alloy-microstructure_EN_16x9
ThumbImaging landscape.cfg 2026-12-11_microstructure-imaging_EN_16x9
ThumbElectricity landscape.cfg 2026-12-12_electricity-from-scratch_EN_16x9
ThumbFlatEarth landscape.cfg 2026-12-13_is-the-earth-flat_EN_16x9
ThumbQuantumPhysics landscape.cfg 2026-12-14_quantum-physics-simply_EN_16x9
ThumbQuantumComputers landscape.cfg 2026-12-15_quantum-computers-simply_EN_16x9
ThumbAlAndalus landscape.cfg 2026-12-05_al-andalus-story_EN_16x9
ThumbBirthday portrait.cfg 2026-12-07_birthday-paradox_EN
ThumbWhatIfMoon portrait.cfg 2026-12-08_what-if-moon-disappeared_EN
ThumbWhatIfMoonAR portrait.cfg 2026-12-08_what-if-moon-disappeared_AR
ThumbBridge portrait.cfg 2026-12-09_bridge-resonance_EN
ThumbBridgeAR portrait.cfg 2026-12-09_bridge-resonance_AR
ThumbIbnAlHaytham portrait.cfg golden-age_ibn-al-haytham_EN
ThumbAlKhwarizmi portrait.cfg golden-age_al-khwarizmi_EN
ThumbAlBiruni portrait.cfg golden-age_al-biruni_EN
ThumbIbnAlHaythamAR portrait.cfg golden-age_ibn-al-haytham_AR
ThumbAlKhwarizmiAR portrait.cfg golden-age_al-khwarizmi_AR
ThumbMet01 landscape.cfg lectures/metallurgy-01_atoms-and-bonding_EN_16x9
ThumbMet02 landscape.cfg lectures/metallurgy-02_crystal-structures_EN_16x9
ThumbMet02A landscape.cfg lectures/metallurgy-02a_counting-atoms-in-a-unit-cell_EN_16x9
ThumbMet02B landscape.cfg lectures/metallurgy-02b_relating-a-and-R_EN_16x9
ThumbMet02C landscape.cfg lectures/metallurgy-02c_coordination-and-packing-factor_EN_16x9
ThumbMet02D landscape.cfg lectures/metallurgy-02d_density-calculations_EN_16x9
ThumbMet02E landscape.cfg lectures/metallurgy-02e_miller-indices-step-by-step_EN_16x9
ThumbMet02F landscape.cfg lectures/metallurgy-02f_linear-and-planar-density_EN_16x9
ThumbMet03 landscape.cfg lectures/metallurgy-03_defects-in-crystals_EN_16x9
ThumbMet03A landscape.cfg lectures/metallurgy-03a_vacancy-calculations_EN_16x9
ThumbMet03B landscape.cfg lectures/metallurgy-03b_composition-wt-and-at_EN_16x9
ThumbMet03C landscape.cfg lectures/metallurgy-03c_grain-size-and-burgers-vector_EN_16x9
ThumbMet04 landscape.cfg lectures/metallurgy-04_diffusion_EN_16x9
ThumbMet04A landscape.cfg lectures/metallurgy-04a_fick1-and-arrhenius_EN_16x9
ThumbMet04B landscape.cfg lectures/metallurgy-04b_fick2-and-erf_EN_16x9
ThumbMet05 landscape.cfg lectures/metallurgy-05_mechanical-properties_EN_16x9
ThumbMet05A landscape.cfg lectures/metallurgy-05a_stress-strain-hooke-poisson_EN_16x9
ThumbMet05B landscape.cfg lectures/metallurgy-05b_reading-a-stress-strain-curve_EN_16x9
ThumbMet06 landscape.cfg lectures/metallurgy-06_strengthening-mechanisms_EN_16x9
ThumbMet06A landscape.cfg lectures/metallurgy-06a_schmids-law_EN_16x9
ThumbMet06B landscape.cfg lectures/metallurgy-06b_hall-petch-and-cold-work_EN_16x9
ThumbMet07 landscape.cfg lectures/metallurgy-07_phase-diagrams_EN_16x9
ThumbMet07A landscape.cfg lectures/metallurgy-07a_tie-lines-and-lever-rule_EN_16x9
ThumbMet07B landscape.cfg lectures/metallurgy-07b_eutectic-calculations_EN_16x9
ThumbMet08 landscape.cfg lectures/metallurgy-08_iron-carbon-and-steels_EN_16x9
ThumbMet08A landscape.cfg lectures/metallurgy-08a_lever-rule-in-steels_EN_16x9
ThumbMet08B landscape.cfg lectures/metallurgy-08b_micrographs-and-steel-names_EN_16x9
ThumbMet09 landscape.cfg lectures/metallurgy-09_heat-treatment_EN_16x9
ThumbMet09A landscape.cfg lectures/metallurgy-09a_heat-treatment-temperatures_EN_16x9
ThumbMet09B landscape.cfg lectures/metallurgy-09b_tempering-and-ms-calculations_EN_16x9
ThumbMet10 landscape.cfg lectures/metallurgy-10_phase-transformations_EN_16x9
ThumbMet10A landscape.cfg lectures/metallurgy-10a_nucleation-calculations_EN_16x9
ThumbMet10B landscape.cfg lectures/metallurgy-10b_avrami-and-ttt-paths_EN_16x9
ThumbMet11 landscape.cfg lectures/metallurgy-11_failure_EN_16x9
ThumbMet11A landscape.cfg lectures/metallurgy-11a_fracture-toughness-calculations_EN_16x9
ThumbMet11B landscape.cfg lectures/metallurgy-11b_fatigue-and-creep-calculations_EN_16x9
ThumbMet12 landscape.cfg lectures/metallurgy-12_corrosion_EN_16x9
ThumbMet12A landscape.cfg lectures/metallurgy-12a_cell-potentials_EN_16x9
ThumbMet12B landscape.cfg lectures/metallurgy-12b_corrosion-rates_EN_16x9
ThumbFun01EN landscape.cfg fun/fun-01_spoon-vs-mug_EN_16x9
ThumbFun01FR landscape.cfg fun/fun-01_spoon-vs-mug_FR_16x9
ThumbFun01AR landscape.cfg fun/fun-01_spoon-vs-mug_AR_16x9
ThumbAlBiruniAR portrait.cfg golden-age_al-biruni_AR
ThumbMicrowaveAR portrait.cfg 2026-11-29_how-does-a-microwave-work_AR
ThumbPenicillinAR portrait.cfg 2026-11-29_penicillin-story_AR
ThumbPenicillinEN portrait.cfg 2026-11-29_penicillin-story_EN
ThumbSkyBlueAR portrait.cfg 2026-11-29_why-is-the-sky-blue_AR
ThumbAnts portrait.cfg 2026-12-01_do-ants-make-sound
ThumbThermo portrait.cfg 2026-12-02_thermochemical-energy-storage
ThumbVenus portrait.cfg 2026-12-02_venus-day-longer-than-year_EN
ThumbHoney portrait.cfg 2026-12-03_honey-never-spoils_EN
ThumbBanana portrait.cfg 2026-12-03_radioactive-banana_EN
ThumbOctopus portrait.cfg 2026-12-04_octopus-three-hearts_EN
ThumbCleopatra portrait.cfg 2026-12-05_cleopatra-closer-to-moon_EN
ThumbStainless portrait.cfg 2026-12-05_why-stainless-steel-does-not-rust
ThumbLightning portrait.cfg 2026-12-06_struck-by-lightning-7-times_EN
LIST
