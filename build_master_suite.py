# -*- coding: utf-8 -*-
"""Builds the Pedodontics portal: python build_master_suite.py

This file holds only what is particular to the subject. Everything else is made by portal-core,
which is edited in the bds-vault repository.
"""

import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [BASE, os.path.join(BASE, "portal-core")]

from content.diagrams_data import FLASHCARDS, LAYMAN_ANALOGIES, generate_svg_schematic
from content.interactive_data import CLASSIFICATION_PRESETS, EXAM_RUBRIC_CRITERIA, SPOTTER_HOTSPOTS
from portal_build import Portal, load_topics

# The content files, in the order the topics appear
TOPIC_FILES = """
    chapters intro_introduction intro_first_dental_visit intro_dental_home intro_pedodontic_clinic intro_practice_management
    dx_oral_examination_diagnosis dx_teeth_identification_numbering dx_radiographic_techniques dx_digital_radiographic_diagnosis
    growth_developmental_milestones growth_theories growth_prenatal_postnatal_head_face growth_assessment_factors dent_tooth_eruption_shedding
    dent_teething dent_development_of_occlusion dent_primary_tooth_morphology behav_child_psychology behav_fear_anxiety behav_psychometric_assessment
    behav_nonpharmacologic_management behav_conscious_sedation behav_handicapped_adolescent prev_infant_oral_health_parent_counseling
    prev_diet_nutrition prev_diet_counseling prev_pit_fissure_sealants prev_plaque_control_children prev_plaque_control_disabled prev_fluorides
    prev_silver_diamine_fluoride ortho_oral_habits ortho_cephalometric_diagnosis ortho_preventive_interceptive ortho_myofunctional_therapy
    ortho_model_analysis ortho_space_management ortho_serial_extraction ortho_removable_appliances caries_dental_caries caries_risk_assessment
    caries_diagnostic_aids caries_early_childhood caries_rampant caries_chemomechanical_removal resto_operative_dentistry resto_restorative_materials
    resto_minimal_intervention resto_atraumatic_restorative_treatment resto_stainless_steel_crowns resto_anterior_crowns resto_zirconia_crowns
    pulp_primary_root_canal_morphology pulp_pulp_periapical_diseases pulp_diagnostic_pulp_testing pulp_endodontic_armamentarium
    pulp_vital_pulp_therapy pulp_nonvital_pulp_therapy pulp_rotary_endodontics pulp_revascularization_regeneration ging_normal_gingiva
    ging_gingivitis_children ging_periodontal_diseases_children surg_infection_control surg_local_anesthesia surg_pediatric_exodontia
    surg_traumatic_injuries_anterior_teeth surg_minor_oral_surgery surg_maxillofacial_trauma hosp_medical_emergencies
    hosp_cardiopulmonary_resuscitation hosp_general_anesthesia hosp_pharmacological_considerations hosp_general_anesthesia_dental_care
    special_handicapped_child special_cleft_lip_palate special_prosthodontic_management special_nasoalveolar_molding path_developmental_anomalies
    path_orofacial_syndromes path_oral_pathologic_conditions path_child_abuse_neglect path_bite_marks path_genetics_disorders
    path_genetic_counselling_therapy adv_laser_principles_types adv_laser_applications_hazards adv_nanosciences adv_dental_implants_children
    adv_biostatistics adv_research_methodology adv_dental_indices cheat_sheet
""".split()

# Read aloud in full by the Voice Walk
SPEECH = {
   
}

if __name__ == "__main__":
    Portal("pedo", BASE).build(
        load_topics(TOPIC_FILES), "Pedodontics", EXAM_RUBRIC_CRITERIA,
        analogies=LAYMAN_ANALOGIES, flashcards=FLASHCARDS, presets=CLASSIFICATION_PRESETS, diagram=generate_svg_schematic,
        spotters=SPOTTER_HOTSPOTS, speech=SPEECH.items(),
    )
