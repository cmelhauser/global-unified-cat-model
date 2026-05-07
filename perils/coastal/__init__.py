"""Coastal inundation peril pipeline (Phase 2 skeleton)."""

STAGES = {
    "01": "01_download_inputs",
    "02": "02_download_era5",
    "03": "03_download_validation",
    "04": "04_process_inputs",
    "05": "05_build_footprints",
    "06": "06_calibrate",
    "07": "07_build_climo",
    "08": "08_build_event_catalog",
    "09": "09_fit_cdf_regional",
    "10": "10_build_smooth_cdf",
    "11": "11_build_occurrence_probs",
    "11b": "11b_prepare_topography",
    "12": "12_apply_mask",
    "13": "13_generate_stochastic_catalog",
    "14": "14_train_governed_ml",
    "15": "15_render_figures",
}

