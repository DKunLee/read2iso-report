/* Verified Stratum B clinical CAR-T targets & disaggregated GTEx v10 / HPA / OpenTargets cards.
 * Generated deterministically from M18B unblinded vault by build_final_figures.py.
 */
window.cartDemoData = [
  {
    "gene": "CD276",
    "ensembl_id": "ENSG00000103855",
    "chrom": "chr15",
    "assay": "RT_PCR_and_flow_cytometry_4Ig_2Ig_B7H3",
    "pmid": "34787059",
    "epitope": {
      "end_1based": 455,
      "label": "4Ig_duplication_epitope",
      "start_1based": 245
    },
    "topology": {
      "uniprot": "Q5ZPR3",
      "length": 534,
      "n_terminal_side": "extracellular",
      "has_signal_peptide": true,
      "is_type_ii": false,
      "has_gpi_anchor": false,
      "tm_spans": [
        [
          467,
          487
        ]
      ]
    },
    "isoforms": [
      {
        "id": "CD276-4Ig-FL",
        "kind": "canonical",
        "retained_ep": 1.0,
        "decoy_bind": 0.0,
        "er_risk": 0.0,
        "drop_all_tm": false,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 1,
        "empirical_decoy": 0
      },
      {
        "id": "CD276-2Ig-deltaIg2",
        "kind": "ectodomain_epitope_skip",
        "retained_ep": 0.1,
        "decoy_bind": 0.0,
        "er_risk": 0.0,
        "drop_all_tm": false,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 0,
        "empirical_decoy": 0
      },
      {
        "id": "CD276-soluble-sB7H3",
        "kind": "tm_loss_soluble_decoy",
        "retained_ep": 0.85,
        "decoy_bind": 0.85,
        "er_risk": 0.0,
        "drop_all_tm": true,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 0,
        "empirical_decoy": 1
      }
    ],
    "safety": {
      "scalar_collapse_forbidden": true,
      "mantri_status": "UNRESOLVED / Controlled-Access",
      "risk_flags": [
        "GTEX_VITAL_ORGAN_HIGH:Heart_Atrial_Appendage",
        "GTEX_VITAL_ORGAN_HIGH:Kidney_Medulla",
        "GTEX_VITAL_ORGAN_HIGH:Liver",
        "GTEX_VITAL_ORGAN_HIGH:Lung"
      ],
      "n_risk_flags": 4,
      "gtex_max_vital_tpm": 26.2,
      "gtex_top_vital": "Lung",
      "gtex_top_vitals": [
        [
          "Lung",
          26.2
        ],
        [
          "Heart Atrial Appendage",
          16.12
        ],
        [
          "Kidney Medulla",
          13.05
        ],
        [
          "Liver",
          12.45
        ],
        [
          "Heart Left Ventricle",
          9.71
        ]
      ],
      "hpa_membrane": true,
      "hpa_secreted": false,
      "hpa_specificity": "Low tissue specificity",
      "hpa_locations": [
        "Vesicles"
      ],
      "ot_phase": 3.0,
      "ot_loeuf": 0.906,
      "ot_liabilities": 0,
      "ot_vital_tox": 0
    }
  },
  {
    "gene": "CD38",
    "ensembl_id": "ENSG00000004468",
    "chrom": "chr4",
    "assay": "flow_cytometry_soluble_CD38_neutralization",
    "pmid": "41037324",
    "epitope": {
      "end_1based": 300,
      "label": "CD38_Cterm_EC",
      "start_1based": 43
    },
    "topology": {
      "uniprot": "P28907",
      "length": 300,
      "n_terminal_side": "intracellular",
      "has_signal_peptide": false,
      "is_type_ii": true,
      "has_gpi_anchor": false,
      "tm_spans": [
        [
          22,
          42
        ]
      ]
    },
    "isoforms": [
      {
        "id": "CD38-mCD38-TypeII",
        "kind": "canonical",
        "retained_ep": 1.0,
        "decoy_bind": 0.0,
        "er_risk": 0.0,
        "drop_all_tm": false,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 1,
        "empirical_decoy": 0
      },
      {
        "id": "CD38-sCD38-soluble",
        "kind": "tm_loss_soluble_decoy",
        "retained_ep": 0.9,
        "decoy_bind": 0.9,
        "er_risk": 0.0,
        "drop_all_tm": true,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": true,
        "empirical_epitope": 0,
        "empirical_decoy": 1
      },
      {
        "id": "CD38-signal-anchor-loss",
        "kind": "signal_anchor_loss_ic",
        "retained_ep": 0.0,
        "decoy_bind": 0.0,
        "er_risk": 0.95,
        "drop_all_tm": true,
        "drop_first_n_tm": 0,
        "drop_sp": true,
        "force_sp": false,
        "empirical_epitope": 0,
        "empirical_decoy": 0
      }
    ],
    "safety": {
      "scalar_collapse_forbidden": true,
      "mantri_status": "UNRESOLVED / Controlled-Access",
      "risk_flags": [
        "OPENTARGETS_SAFETY_LIABILITY"
      ],
      "n_risk_flags": 1,
      "gtex_max_vital_tpm": 7.2,
      "gtex_top_vital": "Brain_Caudate_basal_ganglia",
      "gtex_top_vitals": [
        [
          "Brain Caudate basal ganglia",
          7.2
        ],
        [
          "Lung",
          6.22
        ],
        [
          "Brain Putamen basal ganglia",
          5.53
        ],
        [
          "Brain Nucleus accumbens basal ganglia",
          5.02
        ],
        [
          "Brain Substantia nigra",
          4.02
        ]
      ],
      "hpa_membrane": true,
      "hpa_secreted": false,
      "hpa_specificity": "Tissue enhanced",
      "hpa_locations": [
        "Plasma membrane"
      ],
      "ot_phase": 4.0,
      "ot_loeuf": null,
      "ot_liabilities": 1,
      "ot_vital_tox": 0
    }
  },
  {
    "gene": "CD44",
    "ensembl_id": "ENSG00000026508",
    "chrom": "chr11",
    "assay": "flow_cytometry_and_CD44v6_CART_AML_specificity",
    "pmid": "36163632",
    "epitope": {
      "end_1based": 430,
      "label": "CD44v6_variable_exon",
      "start_1based": 385
    },
    "topology": {
      "uniprot": "P16070",
      "length": 742,
      "n_terminal_side": "extracellular",
      "has_signal_peptide": true,
      "is_type_ii": false,
      "has_gpi_anchor": false,
      "tm_spans": [
        [
          650,
          670
        ]
      ]
    },
    "isoforms": [
      {
        "id": "CD44v6-FL",
        "kind": "canonical",
        "retained_ep": 1.0,
        "decoy_bind": 0.0,
        "er_risk": 0.0,
        "drop_all_tm": false,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 1,
        "empirical_decoy": 0
      },
      {
        "id": "CD44s-deltaV6",
        "kind": "variable_exon_skip",
        "retained_ep": 0.0,
        "decoy_bind": 0.0,
        "er_risk": 0.0,
        "drop_all_tm": false,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 0,
        "empirical_decoy": 0
      },
      {
        "id": "CD44-soluble-sCD44",
        "kind": "tm_loss_soluble_decoy",
        "retained_ep": 0.85,
        "decoy_bind": 0.85,
        "er_risk": 0.0,
        "drop_all_tm": true,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 0,
        "empirical_decoy": 1
      }
    ],
    "safety": {
      "scalar_collapse_forbidden": true,
      "mantri_status": "UNRESOLVED / Controlled-Access",
      "risk_flags": [
        "GTEX_VITAL_ORGAN_HIGH:Brain_Spinal_cord_cervical_c-1",
        "GTEX_VITAL_ORGAN_HIGH:Brain_Substantia_nigra",
        "GTEX_VITAL_ORGAN_HIGH:Heart_Atrial_Appendage",
        "GTEX_VITAL_ORGAN_HIGH:Kidney_Medulla",
        "GTEX_VITAL_ORGAN_HIGH:Lung",
        "HPA_SECRETED_DECOY_RISK"
      ],
      "n_risk_flags": 6,
      "gtex_max_vital_tpm": 104.13,
      "gtex_top_vital": "Lung",
      "gtex_top_vitals": [
        [
          "Lung",
          104.13
        ],
        [
          "Brain Spinal cord cervical c-1",
          23.74
        ],
        [
          "Brain Substantia nigra",
          10.86
        ],
        [
          "Kidney Medulla",
          10.43
        ],
        [
          "Heart Atrial Appendage",
          10.35
        ]
      ],
      "hpa_membrane": true,
      "hpa_secreted": true,
      "hpa_specificity": "Low tissue specificity",
      "hpa_locations": [
        "Plasma membrane",
        "Golgi apparatus",
        "Primary cilium",
        "Cytosol"
      ],
      "ot_phase": 3.0,
      "ot_loeuf": 0.7,
      "ot_liabilities": 0,
      "ot_vital_tox": 0
    }
  },
  {
    "gene": "EGFR",
    "ensembl_id": "ENSG00000146648",
    "chrom": "chr7",
    "assay": "flow_cytometry_and_EGFRvIII_CART_GBM",
    "pmid": "31727131",
    "epitope": {
      "end_1based": 300,
      "label": "EGFR_domainI_II_EC",
      "start_1based": 30
    },
    "topology": {
      "uniprot": "P00533",
      "length": 1210,
      "n_terminal_side": "extracellular",
      "has_signal_peptide": true,
      "is_type_ii": false,
      "has_gpi_anchor": false,
      "tm_spans": [
        [
          646,
          668
        ]
      ]
    },
    "isoforms": [
      {
        "id": "EGFR-WT-FL",
        "kind": "canonical",
        "retained_ep": 1.0,
        "decoy_bind": 0.0,
        "er_risk": 0.0,
        "drop_all_tm": false,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 1,
        "empirical_decoy": 0
      },
      {
        "id": "EGFRvIII-deltaEx2-7",
        "kind": "ectodomain_deletion",
        "retained_ep": 0.05,
        "decoy_bind": 0.0,
        "er_risk": 0.15,
        "drop_all_tm": false,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 0,
        "empirical_decoy": 0
      },
      {
        "id": "EGFR-sEGFR-p110-soluble",
        "kind": "tm_loss_soluble_decoy",
        "retained_ep": 0.92,
        "decoy_bind": 0.92,
        "er_risk": 0.0,
        "drop_all_tm": true,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 0,
        "empirical_decoy": 1
      }
    ],
    "safety": {
      "scalar_collapse_forbidden": true,
      "mantri_status": "UNRESOLVED / Controlled-Access",
      "risk_flags": [
        "GTEX_VITAL_ORGAN_HIGH:Kidney_Medulla",
        "GTEX_VITAL_ORGAN_HIGH:Liver",
        "GTEX_VITAL_ORGAN_HIGH:Lung",
        "HPA_SECRETED_DECOY_RISK",
        "OPENTARGETS_SAFETY_LIABILITY",
        "OPENTARGETS_VITAL_TOX_FLAG"
      ],
      "n_risk_flags": 6,
      "gtex_max_vital_tpm": 22.67,
      "gtex_top_vital": "Lung",
      "gtex_top_vitals": [
        [
          "Lung",
          22.67
        ],
        [
          "Liver",
          17.07
        ],
        [
          "Kidney Medulla",
          11.58
        ],
        [
          "Brain Caudate basal ganglia",
          7.99
        ],
        [
          "Brain Nucleus accumbens basal ganglia",
          7.51
        ]
      ],
      "hpa_membrane": true,
      "hpa_secreted": true,
      "hpa_specificity": "Low tissue specificity",
      "hpa_locations": [
        "Golgi apparatus",
        "Plasma membrane",
        "Cell Junctions",
        "Primary cilium",
        "Basal body",
        "Mid piece",
        "Principal piece",
        "End piece"
      ],
      "ot_phase": 4.0,
      "ot_loeuf": 0.505,
      "ot_liabilities": 21,
      "ot_vital_tox": 6
    }
  },
  {
    "gene": "ERBB2",
    "ensembl_id": "ENSG00000141736",
    "chrom": "chr17",
    "assay": "surface_HER2_d16HER2_trastuzumab_flow_cytometry",
    "pmid": "27641338",
    "epitope": {
      "end_1based": 650,
      "label": "HER2_juxtamembrane_ex16",
      "start_1based": 550
    },
    "topology": {
      "uniprot": "P04626",
      "length": 1255,
      "n_terminal_side": "extracellular",
      "has_signal_peptide": true,
      "is_type_ii": false,
      "has_gpi_anchor": false,
      "tm_spans": [
        [
          653,
          675
        ]
      ]
    },
    "isoforms": [
      {
        "id": "ERBB2-WT-FL",
        "kind": "canonical",
        "retained_ep": 1.0,
        "decoy_bind": 0.0,
        "er_risk": 0.0,
        "drop_all_tm": false,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 1,
        "empirical_decoy": 0
      },
      {
        "id": "ERBB2-d16HER2-deltaEx16",
        "kind": "juxtamembrane_epitope_del",
        "retained_ep": 0.15,
        "decoy_bind": 0.0,
        "er_risk": 0.05,
        "drop_all_tm": false,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 0,
        "empirical_decoy": 0
      },
      {
        "id": "ERBB2-Herstatin-soluble",
        "kind": "tm_loss_soluble_decoy",
        "retained_ep": 0.88,
        "decoy_bind": 0.88,
        "er_risk": 0.0,
        "drop_all_tm": true,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 0,
        "empirical_decoy": 1
      }
    ],
    "safety": {
      "scalar_collapse_forbidden": true,
      "mantri_status": "UNRESOLVED / Controlled-Access",
      "risk_flags": [
        "GTEX_VITAL_ORGAN_HIGH:Heart_Atrial_Appendage",
        "GTEX_VITAL_ORGAN_HIGH:Heart_Left_Ventricle",
        "GTEX_VITAL_ORGAN_HIGH:Kidney_Cortex",
        "GTEX_VITAL_ORGAN_HIGH:Kidney_Medulla",
        "GTEX_VITAL_ORGAN_HIGH:Liver",
        "GTEX_VITAL_ORGAN_HIGH:Lung"
      ],
      "n_risk_flags": 8,
      "gtex_max_vital_tpm": 92.29,
      "gtex_top_vital": "Kidney_Medulla",
      "gtex_top_vitals": [
        [
          "Kidney Medulla",
          92.29
        ],
        [
          "Kidney Cortex",
          53.79
        ],
        [
          "Lung",
          48.89
        ],
        [
          "Heart Atrial Appendage",
          38.15
        ],
        [
          "Heart Left Ventricle",
          21.17
        ]
      ],
      "hpa_membrane": true,
      "hpa_secreted": false,
      "hpa_specificity": "Low tissue specificity",
      "hpa_locations": [
        "Plasma membrane",
        "Nucleoplasm",
        "Cytosol"
      ],
      "ot_phase": 4.0,
      "ot_loeuf": 0.507,
      "ot_liabilities": 3,
      "ot_vital_tox": 2
    }
  },
  {
    "gene": "FAS",
    "ensembl_id": "ENSG00000026103",
    "chrom": "chr10",
    "assay": "flow_cytometry_membrane_Fas_and_ELISA_soluble_sFas",
    "pmid": "15833141",
    "epitope": {
      "end_1based": 173,
      "label": "Fas_CRD_EC",
      "start_1based": 26
    },
    "topology": {
      "uniprot": "P25445",
      "length": 335,
      "n_terminal_side": "extracellular",
      "has_signal_peptide": true,
      "is_type_ii": false,
      "has_gpi_anchor": false,
      "tm_spans": [
        [
          174,
          190
        ]
      ]
    },
    "isoforms": [
      {
        "id": "FAS-mFas-FL",
        "kind": "canonical",
        "retained_ep": 1.0,
        "decoy_bind": 0.0,
        "er_risk": 0.0,
        "drop_all_tm": false,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 1,
        "empirical_decoy": 0
      },
      {
        "id": "FAS-sFas-deltaEx6",
        "kind": "tm_loss_soluble_decoy",
        "retained_ep": 0.95,
        "decoy_bind": 0.95,
        "er_risk": 0.0,
        "drop_all_tm": true,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 0,
        "empirical_decoy": 1
      }
    ],
    "safety": {
      "scalar_collapse_forbidden": true,
      "mantri_status": "UNRESOLVED / Controlled-Access",
      "risk_flags": [
        "HPA_SECRETED_DECOY_RISK",
        "OPENTARGETS_SAFETY_LIABILITY",
        "HIGH_GENETIC_CONSTRAINT_LOEUF"
      ],
      "n_risk_flags": 3,
      "gtex_max_vital_tpm": 9.44,
      "gtex_top_vital": "Lung",
      "gtex_top_vitals": [
        [
          "Lung",
          9.44
        ],
        [
          "Heart Atrial Appendage",
          1.42
        ],
        [
          "Liver",
          1.4
        ],
        [
          "Kidney Medulla",
          1.15
        ],
        [
          "Kidney Cortex",
          1.14
        ]
      ],
      "hpa_membrane": true,
      "hpa_secreted": true,
      "hpa_specificity": "Low tissue specificity",
      "hpa_locations": [
        "Plasma membrane",
        "Nuclear bodies",
        "Cytosol"
      ],
      "ot_phase": null,
      "ot_loeuf": 0.316,
      "ot_liabilities": 1,
      "ot_vital_tox": 0
    }
  },
  {
    "gene": "GPC3",
    "ensembl_id": "ENSG00000147257",
    "chrom": "chrX",
    "assay": "flow_cytometry_ELISA_shed_sGPC3_and_antiGPC3_CART",
    "pmid": "33833049",
    "epitope": {
      "end_1based": 550,
      "label": "GPC3_ectodomain",
      "start_1based": 25
    },
    "topology": {
      "uniprot": "P51654",
      "length": 580,
      "n_terminal_side": "extracellular",
      "has_signal_peptide": true,
      "is_type_ii": false,
      "has_gpi_anchor": true,
      "tm_spans": []
    },
    "isoforms": [
      {
        "id": "GPC3-FL-GPI",
        "kind": "gpi_anchored_abstain",
        "retained_ep": 1.0,
        "decoy_bind": 0.0,
        "er_risk": 0.0,
        "drop_all_tm": false,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 1,
        "empirical_decoy": 0
      }
    ],
    "safety": {
      "scalar_collapse_forbidden": true,
      "mantri_status": "UNRESOLVED / Controlled-Access",
      "risk_flags": [
        "GTEX_VITAL_ORGAN_HIGH:Heart_Atrial_Appendage",
        "GTEX_VITAL_ORGAN_HIGH:Kidney_Cortex",
        "GTEX_VITAL_ORGAN_HIGH:Kidney_Medulla",
        "GTEX_VITAL_ORGAN_HIGH:Lung",
        "HIGH_GENETIC_CONSTRAINT_LOEUF"
      ],
      "n_risk_flags": 5,
      "gtex_max_vital_tpm": 175.72,
      "gtex_top_vital": "Lung",
      "gtex_top_vitals": [
        [
          "Lung",
          175.72
        ],
        [
          "Kidney Medulla",
          72.98
        ],
        [
          "Kidney Cortex",
          16.25
        ],
        [
          "Heart Atrial Appendage",
          13.66
        ],
        [
          "Heart Left Ventricle",
          2.28
        ]
      ],
      "hpa_membrane": true,
      "hpa_secreted": false,
      "hpa_specificity": "Tissue enriched",
      "hpa_locations": [
        "Plasma membrane"
      ],
      "ot_phase": 3.0,
      "ot_loeuf": 0.225,
      "ot_liabilities": 0,
      "ot_vital_tox": 0
    }
  },
  {
    "gene": "GPRC5D",
    "ensembl_id": "ENSG00000111291",
    "chrom": "chr12",
    "assay": "scRNA_WGS_and_clinical_CART_antigen_escape",
    "pmid": "37653344",
    "epitope": {
      "end_1based": 30,
      "label": "GPRC5D_Nterm_EC",
      "start_1based": 1
    },
    "topology": {
      "uniprot": "Q9NZD1",
      "length": 345,
      "n_terminal_side": "extracellular",
      "has_signal_peptide": false,
      "is_type_ii": false,
      "has_gpi_anchor": false,
      "tm_spans": [
        [
          28,
          48
        ],
        [
          64,
          84
        ],
        [
          94,
          114
        ],
        [
          124,
          144
        ],
        [
          168,
          188
        ],
        [
          205,
          225
        ],
        [
          240,
          260
        ]
      ]
    },
    "isoforms": [
      {
        "id": "GPRC5D-7TM-FL",
        "kind": "canonical",
        "retained_ep": 1.0,
        "decoy_bind": 0.0,
        "er_risk": 0.0,
        "drop_all_tm": false,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 1,
        "empirical_decoy": 0
      },
      {
        "id": "GPRC5D-trunc-escape",
        "kind": "tm_truncation_escape",
        "retained_ep": 0.0,
        "decoy_bind": 0.0,
        "er_risk": 0.9,
        "drop_all_tm": true,
        "drop_first_n_tm": 0,
        "drop_sp": true,
        "force_sp": false,
        "empirical_epitope": 0,
        "empirical_decoy": 0
      }
    ],
    "safety": {
      "scalar_collapse_forbidden": true,
      "mantri_status": "UNRESOLVED / Controlled-Access",
      "risk_flags": [],
      "n_risk_flags": 0,
      "gtex_max_vital_tpm": 5.37,
      "gtex_top_vital": "Lung",
      "gtex_top_vitals": [
        [
          "Lung",
          5.37
        ],
        [
          "Kidney Medulla",
          0.68
        ],
        [
          "Heart Atrial Appendage",
          0.49
        ],
        [
          "Liver",
          0.44
        ],
        [
          "Kidney Cortex",
          0.36
        ]
      ],
      "hpa_membrane": true,
      "hpa_secreted": false,
      "hpa_specificity": "Tissue enriched",
      "hpa_locations": [],
      "ot_phase": 4.0,
      "ot_loeuf": 0.993,
      "ot_liabilities": 0,
      "ot_vital_tox": 0
    }
  },
  {
    "gene": "MS4A1",
    "ensembl_id": "ENSG00000156738",
    "chrom": "chr11",
    "assay": "flow_cytometry_CD20_surface_loss_and_cryptic_splicing",
    "pmid": "41993182",
    "epitope": {
      "end_1based": 188,
      "label": "CD20_ECL2_rituximab",
      "start_1based": 142
    },
    "topology": {
      "uniprot": "P11836",
      "length": 297,
      "n_terminal_side": "intracellular",
      "has_signal_peptide": false,
      "is_type_ii": false,
      "has_gpi_anchor": false,
      "tm_spans": [
        [
          57,
          78
        ],
        [
          85,
          105
        ],
        [
          121,
          141
        ],
        [
          189,
          209
        ]
      ]
    },
    "isoforms": [
      {
        "id": "MS4A1-CD20-4TM-FL",
        "kind": "canonical",
        "retained_ep": 1.0,
        "decoy_bind": 0.0,
        "er_risk": 0.0,
        "drop_all_tm": false,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 1,
        "empirical_decoy": 0
      },
      {
        "id": "MS4A1-skipTM1-parity-flip",
        "kind": "odd_tm_skip_parity_flip",
        "retained_ep": 1.0,
        "decoy_bind": 0.0,
        "er_risk": 0.25,
        "drop_all_tm": false,
        "drop_first_n_tm": 1,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 0,
        "empirical_decoy": 0
      },
      {
        "id": "MS4A1-cryptic-trunc-NMD",
        "kind": "cryptic_ptc_loss",
        "retained_ep": 0.0,
        "decoy_bind": 0.0,
        "er_risk": 1.0,
        "drop_all_tm": true,
        "drop_first_n_tm": 0,
        "drop_sp": true,
        "force_sp": false,
        "empirical_epitope": 0,
        "empirical_decoy": 0
      }
    ],
    "safety": {
      "scalar_collapse_forbidden": true,
      "mantri_status": "UNRESOLVED / Controlled-Access",
      "risk_flags": [],
      "n_risk_flags": 0,
      "gtex_max_vital_tpm": 3.65,
      "gtex_top_vital": "Lung",
      "gtex_top_vitals": [
        [
          "Lung",
          3.65
        ],
        [
          "Liver",
          0.63
        ],
        [
          "Kidney Cortex",
          0.63
        ],
        [
          "Kidney Medulla",
          0.22
        ],
        [
          "Brain Spinal cord cervical c-1",
          0.21
        ]
      ],
      "hpa_membrane": true,
      "hpa_secreted": false,
      "hpa_specificity": "Tissue enriched",
      "hpa_locations": [
        "Plasma membrane"
      ],
      "ot_phase": 4.0,
      "ot_loeuf": null,
      "ot_liabilities": 0,
      "ot_vital_tox": 0
    }
  },
  {
    "gene": "PDCD1",
    "ensembl_id": "ENSG00000188389",
    "chrom": "chr2",
    "assay": "flow_cytometry_mPD1_and_ELISA_sPD1",
    "pmid": "37718766",
    "epitope": {
      "end_1based": 170,
      "label": "PD1_IgV_EC",
      "start_1based": 21
    },
    "topology": {
      "uniprot": "Q15116",
      "length": 288,
      "n_terminal_side": "extracellular",
      "has_signal_peptide": true,
      "is_type_ii": false,
      "has_gpi_anchor": false,
      "tm_spans": [
        [
          171,
          191
        ]
      ]
    },
    "isoforms": [
      {
        "id": "PDCD1-mPD1-FL",
        "kind": "canonical",
        "retained_ep": 1.0,
        "decoy_bind": 0.0,
        "er_risk": 0.0,
        "drop_all_tm": false,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 1,
        "empirical_decoy": 0
      },
      {
        "id": "PDCD1-sPD1-deltaEx3",
        "kind": "tm_loss_soluble_decoy",
        "retained_ep": 0.94,
        "decoy_bind": 0.94,
        "er_risk": 0.0,
        "drop_all_tm": true,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 0,
        "empirical_decoy": 1
      }
    ],
    "safety": {
      "scalar_collapse_forbidden": true,
      "mantri_status": "UNRESOLVED / Controlled-Access",
      "risk_flags": [],
      "n_risk_flags": 0,
      "gtex_max_vital_tpm": 5.21,
      "gtex_top_vital": "Heart_Atrial_Appendage",
      "gtex_top_vitals": [
        [
          "Heart Atrial Appendage",
          5.21
        ],
        [
          "Lung",
          3.37
        ],
        [
          "Heart Left Ventricle",
          0.84
        ],
        [
          "Kidney Cortex",
          0.54
        ],
        [
          "Brain Caudate basal ganglia",
          0.46
        ]
      ],
      "hpa_membrane": true,
      "hpa_secreted": false,
      "hpa_specificity": "Tissue enhanced",
      "hpa_locations": [],
      "ot_phase": 4.0,
      "ot_loeuf": 0.719,
      "ot_liabilities": 0,
      "ot_vital_tox": 0
    }
  },
  {
    "gene": "ROR1",
    "ensembl_id": "ENSG00000185483",
    "chrom": "chr1",
    "assay": "flow_cytometry_and_WB_ROR1_isoforms_CLL_n38",
    "pmid": "24205204",
    "epitope": {
      "end_1based": 400,
      "label": "ROR1_Ig_Frizzled_Kringle_EC",
      "start_1based": 30
    },
    "topology": {
      "uniprot": "Q01973",
      "length": 937,
      "n_terminal_side": "extracellular",
      "has_signal_peptide": true,
      "is_type_ii": false,
      "has_gpi_anchor": false,
      "tm_spans": [
        [
          407,
          427
        ]
      ]
    },
    "isoforms": [
      {
        "id": "ROR1-FL",
        "kind": "canonical",
        "retained_ep": 1.0,
        "decoy_bind": 0.0,
        "er_risk": 0.0,
        "drop_all_tm": false,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 1,
        "empirical_decoy": 0
      },
      {
        "id": "ROR1-soluble-tROR1",
        "kind": "tm_loss_soluble_decoy",
        "retained_ep": 0.86,
        "decoy_bind": 0.86,
        "er_risk": 0.0,
        "drop_all_tm": true,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 0,
        "empirical_decoy": 1
      },
      {
        "id": "ROR1-intracellular-trunc",
        "kind": "sp_tm_loss_ic",
        "retained_ep": 0.0,
        "decoy_bind": 0.0,
        "er_risk": 0.9,
        "drop_all_tm": true,
        "drop_first_n_tm": 0,
        "drop_sp": true,
        "force_sp": false,
        "empirical_epitope": 0,
        "empirical_decoy": 0
      }
    ],
    "safety": {
      "scalar_collapse_forbidden": true,
      "mantri_status": "UNRESOLVED / Controlled-Access",
      "risk_flags": [
        "HPA_SECRETED_DECOY_RISK"
      ],
      "n_risk_flags": 1,
      "gtex_max_vital_tpm": 5.03,
      "gtex_top_vital": "Lung",
      "gtex_top_vitals": [
        [
          "Lung",
          5.03
        ],
        [
          "Heart Atrial Appendage",
          1.94
        ],
        [
          "Heart Left Ventricle",
          1.83
        ],
        [
          "Brain Cerebellum",
          1.73
        ],
        [
          "Brain Cerebellar Hemisphere",
          1.61
        ]
      ],
      "hpa_membrane": true,
      "hpa_secreted": true,
      "hpa_specificity": "Tissue enhanced",
      "hpa_locations": [],
      "ot_phase": 3.0,
      "ot_loeuf": 0.354,
      "ot_liabilities": 0,
      "ot_vital_tox": 0
    }
  },
  {
    "gene": "TNFRSF17",
    "ensembl_id": "ENSG00000048462",
    "chrom": "chr16",
    "assay": "ELISA_plasma_sBCMA_and_antiBCMA_CART_monitoring",
    "pmid": "35723356",
    "epitope": {
      "end_1based": 54,
      "label": "BCMA_Nterm_EC",
      "start_1based": 1
    },
    "topology": {
      "uniprot": "Q02223",
      "length": 184,
      "n_terminal_side": "extracellular",
      "has_signal_peptide": false,
      "is_type_ii": false,
      "has_gpi_anchor": false,
      "tm_spans": [
        [
          55,
          77
        ]
      ]
    },
    "isoforms": [
      {
        "id": "TNFRSF17-mBCMA-FL",
        "kind": "canonical",
        "retained_ep": 1.0,
        "decoy_bind": 0.0,
        "er_risk": 0.0,
        "drop_all_tm": false,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": false,
        "empirical_epitope": 1,
        "empirical_decoy": 0
      },
      {
        "id": "TNFRSF17-sBCMA-soluble",
        "kind": "tm_loss_soluble_decoy",
        "retained_ep": 0.95,
        "decoy_bind": 0.95,
        "er_risk": 0.0,
        "drop_all_tm": true,
        "drop_first_n_tm": 0,
        "drop_sp": false,
        "force_sp": true,
        "empirical_epitope": 0,
        "empirical_decoy": 1
      }
    ],
    "safety": {
      "scalar_collapse_forbidden": true,
      "mantri_status": "UNRESOLVED / Controlled-Access",
      "risk_flags": [],
      "n_risk_flags": 0,
      "gtex_max_vital_tpm": 0.77,
      "gtex_top_vital": "Lung",
      "gtex_top_vitals": [
        [
          "Lung",
          0.77
        ],
        [
          "Brain Cerebellar Hemisphere",
          0.22
        ],
        [
          "Brain Caudate basal ganglia",
          0.2
        ],
        [
          "Brain Putamen basal ganglia",
          0.2
        ],
        [
          "Brain Cerebellum",
          0.2
        ]
      ],
      "hpa_membrane": true,
      "hpa_secreted": false,
      "hpa_specificity": "Tissue enhanced",
      "hpa_locations": [
        "Golgi apparatus",
        "Mitotic spindle"
      ],
      "ot_phase": 4.0,
      "ot_loeuf": null,
      "ot_liabilities": 0,
      "ot_vital_tox": 0
    }
  }
];
