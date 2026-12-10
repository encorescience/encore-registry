"""Loading and measures for Dunn et al. (2025), Curr Biol, on DANDI:001623 and Zenodo 17353307.

DANDI:001623 holds the raw volumetric GCaMP and NeuroPAL images only (no traces, identities,
command states or stimulation times). The paper's processed recordings (dF/F, NeuroPAL
identities, the AVA command states and the stimulation events) are the pickled data-class
objects the authors deposited for this paper on Zenodo, record 17353307, one file per
recording, named by the same recording id as the dandiset's subjects. They are read here in
memory, without the authors' class: the pickle's state is restored onto a plain object.

Where parameters come from:
- Frame rate, z size, stimulation frames and the side of the worm near the objective follow the
  authors' data class (lib/wbliveDataClass.py at commit 98016334: get_fps, get_zsize,
  get_stim_dataframe, get_worm_side_near_objective, get_state_matched_onsets_offsets), which the
  claims' criteria cite through the figure notebooks.
- Command states are the AVA trace state of the AVA neuron on the side near the objective, codes
  1 to 5 = low, rise, high, fall1 (V), fall2 (D) (tracestate_names in each pickle).
- Recording lists per strain and the stimulation-target dictionary are from
  shared_globals_and_stylization_paper_20250915.py at the same commit (claims file, "Code read").
"""
import io
import pickle
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import requests

DANDISET = "001623"
DANDI_VERSION = "0.251015.0312"
ZENODO_RECORD = "17353307"
CODE_COMMIT = "98016334b89ef087bdf39de938dad52a2cc8a47a"
STATE_NAMES = ["low", "rise", "high", "fall1 (V)", "fall2 (D)"]  # codes 1..5

# Recording lists, shared_globals_and_stylization_paper_20250915.py lines 63 to 78.
FC121_recs = ['20221106-21-00-09', '20221106-21-23-19', '20221106-21-47-31', '20221215-22-02-55', '20230412-20-15-17', '20230502-20-05-02', '20230502-20-41-23', '20230506-12-56-00', '20230506-13-32-08', '20230506-14-24-57', '20230510-12-53-34', '20230510-13-25-46', '20230909-16-14-25', '20230909-16-48-09', '20230921-17-15-33']
FC128_recs = ['20230322-21-09-13', '20230322-21-41-10', '20230322-22-12-12', '20230322-22-43-03', '20230510-15-49-47', '20230510-16-36-46', '20230604-15-10-44', '20230604-15-50-12', '20230604-16-22-56', '20230604-17-09-01', '20230903-18-20-19', '20230903-19-07-30', '20230904-15-59-40', '20230909-14-26-56', '20230909-15-40-07']
FC111_recs = ['20230322-18-57-04', '20230322-20-16-50', '20230506-15-01-45', '20230506-15-33-51', '20220426-11-26-14', '20220426-11-32-18', '20220316-15-34-20', '20220302-11-45-51', '20230903-16-32-28', '20230903-17-18-45', '20230904-15-09-05', '20230904-14-30-52', '20230903-15-10-21']
FC111_20240628 = ['20220426-11-32-18', '20230317-12-27-51', '20230317-12-51-42', '20230322-18-57-04', '20230322-20-16-50', '20230506-15-01-45', '20230506-15-33-51', '20230903-17-18-45', '20230904-14-30-52', '20230904-15-09-05']
FC134_recs = ['20240426-22-49-55', '20240426-23-12-40', '20240427-12-43-44', '20240430-20-31-05', '20240430-21-04-44', '20240526-17-36-55', '20240526-18-19-39', '20240526-19-18-14', '20240526-19-51-22']
FC134_recs_20240801 = ['20240626-12-35-05', '20240626-13-22-25', '20240626-13-55-40', '20240626-14-30-55', '20240626-15-08-33', '20240629-14-14-08', '20240629-14-48-32', '20240629-17-55-55', '20240629-20-22-10', '20240629-20-59-45', '20240714-15-24-26', '20240714-16-04-26', '20240714-17-28-58', '20240724-14-26-00', '20240724-15-07-00', '20240724-15-48-55', '20240724-16-28-26', '20240724-17-40-58']
FC134_recs_20240829 = ['20240828-14-16-29', '20240828-14-57-38', '20240828-15-51-58', '20240828-16-23-54', '20240828-17-07-39', '20240829-13-00-31', '20240829-13-39-15']
FC134_recs_IAA = ['20240902-15-36-41', '20240902-16-12-10', '20240902-16-53-12', '20240902-17-33-24', '20240902-18-09-07', '20240902-18-51-10', '20240902-20-11-40', '20240904-14-55-14', '20240904-15-32-57', '20240904-16-13-38', '20240904-16-51-21', '20240904-17-29-27']
FC134_recs_20240917 = ['20240917-20-18-26', '20240917-20-52-20', '20240917-21-32-57', '20240917-22-37-14']
FC134_recs_all = FC134_recs + FC134_recs_20240801 + FC134_recs_20240829 + FC134_recs_IAA + FC134_recs_20240917
FC134_recs_osc_fit_20241103 = ['20240626-13-55-40', '20240626-14-30-55', '20240629-17-55-55', '20240629-20-59-45', '20240714-17-28-58', '20240724-15-07-00', '20240724-16-28-26', '20240828-14-16-29', '20240828-14-57-38', '20240828-15-51-58', '20240828-16-23-54', '20240829-13-39-15', '20240902-15-36-41', '20240902-16-12-10', '20240902-16-53-12', '20240902-17-33-24', '20240902-18-09-07', '20240902-20-11-40', '20240904-14-55-14', '20240904-16-13-38', '20240904-16-51-21', '20240904-17-29-27', '20240917-20-18-26', '20240917-20-52-20', '20240917-21-32-57']

# stim_localization_dict, shared_globals_and_stylization_paper_20250915.py line 635: the target of
# each stimulation (by its index in the recording) in the FC121 and FC128 recordings.
STIM_TARGETS = {
    '20221106-21-00-09': {'SMDV': [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 16, 17, 18, 19], 'SMDD': [9, 11, 12, 13, 14, 15]},
    '20221106-21-23-19': {'SMDV': [0, 1, 4, 5, 10, 11, 12, 13, 14, 15, 16, 17, 22, 23, 24, 25, 26, 27, 28, 29], 'RIV': [2, 3], 'SMDD': [6, 7, 8, 9, 18, 19, 20, 21]},
    '20221106-21-47-31': {'SMDV': [0, 1, 2, 3, 4, 5, 6, 15, 16, 17, 18, 19, 20], 'SMDD': [7, 8, 9, 10, 11, 12, 13, 14, 21, 22, 23]},
    '20221215-22-02-55': {'SMDV': [0, 4, 7], 'SMDD': [1, 5], 'RIV': [2], 'wf': [3, 8, 9], '': [6]},
    '20230412-20-15-17': {'wf': [0, 1], 'SMDV': [2, 3, 10, 11, 12, 13, 14, 15, 22, 23, 26, 27], 'SMDD': [4, 5, 6, 7, 8, 9, 16, 17, 18, 19, 20, 21, 24, 25, 28, 29]},
    '20230502-20-05-02': {'wf': [0, 1], 'SMDV': [2, 3, 4, 5, 6, 7], 'SMDD': [8, 9, 10]},
    '20230502-20-41-23': {'wf': [0], 'SMDV': [1, 2, 3, 7, 8], 'SMDD': [4, 5, 6, 9, 10]},
    '20230506-12-56-00': {'wf': [0], 'SMDV': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]},
    '20230506-13-32-08': {'wf': [0], 'SMDV': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]},
    '20230506-14-24-57': {'wf': [0], 'SMDV': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]},
    '20230510-12-53-34': {'SMDV': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]},
    '20230510-13-25-46': {'SMDV': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]},
    '20230909-16-14-25': {'wf': [1], 'SMDV': [0, 11], 'SMDD': [5, 6, 12, 14], 'RIV': [2, 3, 4, 7, 8, 9, 10, 13, 15, 16]},
    '20230909-16-48-09': {'wf': [], 'SMDV': [0, 3, 8, 13], 'SMDD': [6, 7, 9, 10, 16], 'RIV': [1, 2, 4, 5, 11, 12, 14, 15]},
    '20230921-17-15-33': {'wf': [1], 'SMDV': [0], 'SMDD': [], 'RIV': [2, 3, 4, 5, 6]},
    '20230322-21-09-13': {'wf': [0, 17, 28], 'nrD': [1, 2, 3, 4, 5, 11, 12, 13, 23, 24, 25, 26, 27], 'nrV': [6, 7, 8, 9, 10, 14, 15, 16, 18, 19, 20, 21, 22]},
    '20230322-21-41-10': {'wf': [0, 1, 11], 'nrD': [2, 3, 4, 15, 16, 17, 18, 19, 20, 21, 22, 23], 'nrV': [5, 6, 7, 8, 9, 10, 12, 13, 14, 24, 25, 26, 27]},
    '20230322-22-12-12': {'nrD': [0, 1, 2, 3, 5, 6, 7, 17, 18, 19, 20, 21, 22, 28, 29], 'wf': [4], 'nrV': [8, 9, 10, 11, 12, 13, 14, 15, 16, 23, 24, 25, 26, 27]},
    '20230322-22-43-03': {'nrD': [0, 1, 7, 8, 9, 10, 18, 19, 20, 21, 22, 23, 24, 31, 32, 33, 34, 35, 36], 'wf': [2, 11, 37], 'nrV': [3, 4, 5, 6, 12, 13, 14, 15, 16, 17, 25, 26, 27, 28, 29, 30]},
    '20230510-15-49-47': {'wf': [0, 4], 'nrD': [1], 'nrV': [2, 3, 5, 6, 7, 8, 9]},
    '20230510-16-36-46': {'nrV': [0, 1, 2, 3, 4, 5]},
    '20230604-15-10-44': {'nrD': list(range(20))},
    '20230604-15-50-12': {'nrD': list(range(23))},
    '20230604-16-22-56': {'nrD': [0, 1, 2, 3, 4, 5, 6, 7, 8, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21], 'nrV': [9, 10, 11]},
    '20230604-17-09-01': {'nrD': list(range(18)), 'nrV': [18, 19, 20, 21]},
    '20230903-18-20-19': {'wf': [], 'nrD': list(range(10)), 'nrV': []},
    '20230903-19-07-30': {'wf': [], 'nrD': [0, 1, 2, 4, 5, 6, 7, 8, 9, 10], 'nrV': [3]},
    '20230904-15-59-40': {'wf': [], 'nrD': list(range(15)), 'nrV': []},
    '20230909-14-26-56': {'wf': [7], 'nrD': [0, 1, 2, 3, 4, 5, 6, 8, 9, 19, 20, 21], 'nrV': [10, 11, 12, 13, 14, 15, 16, 17, 18]},
    '20230909-15-40-07': {'wf': [], 'nrD': [0, 1, 2, 5, 6, 7, 8, 9, 10, 11, 12, 13], 'nrV': [3], 'SMDV': [4]},
}


# halt_continue_dict, shared_globals_and_stylization_paper_20250915.py line 269: the manual label of
# each stimulation during REV (halt: REV terminated right after it; continue).
HALT_CONTINUE = {
    '20221106-21-00-09': {'halt_stim_ndxs': [2, 3, 4, 5, 6, 7, 9, 13, 16, 18, 19], 'continue_stim_ndxs': [8, 10, 11, 12, 14, 15, 17]},
    '20221106-21-23-19': {'halt_stim_ndxs': [1, 5, 11, 12, 17, 20, 27, 29], 'continue_stim_ndxs': [0, 3, 6, 7, 8, 9, 10, 14, 15, 16, 18, 19, 22, 23, 26, 28]},
    '20221106-21-47-31': {'halt_stim_ndxs': [1, 3, 6, 8, 10, 12, 15, 16, 19, 21], 'continue_stim_ndxs': [0, 2, 4, 5, 7, 9, 11, 13, 14, 18, 20]},
    '20221215-21-39-45': {'halt_stim_ndxs': [0, 1, 3, 5, 9, 11, 13, 15, 17], 'continue_stim_ndxs': [2, 4, 6, 7, 8, 10, 12, 14]},
    '20221215-22-02-55': {'halt_stim_ndxs': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], 'continue_stim_ndxs': []},
    '20220412-19-06-33': {'halt_stim_ndxs': [3, 11, 15], 'continue_stim_ndxs': [1, 2, 7, 8, 9, 10, 13, 14, 17, 18, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32]},
    '20230412-19-41-04': {'halt_stim_ndxs': [0, 4, 7, 16, 19], 'continue_stim_ndxs': [1, 2, 3, 5, 6, 9, 10, 11, 12, 13, 14, 17, 18, 21, 22]},
    '20230412-20-15-17': {'halt_stim_ndxs': [0, 3, 5, 11, 15, 17], 'continue_stim_ndxs': [2, 4, 6, 8, 9, 10, 12, 13, 14, 16, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29]},
    '20230502-20-05-02': {'halt_stim_ndxs': [3, 8], 'continue_stim_ndxs': [4, 5, 6, 7, 9]},
    '20230502-20-41-23': {'halt_stim_ndxs': [0], 'continue_stim_ndxs': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]},
    '20230506-12-56-00': {'halt_stim_ndxs': [1, 2, 4, 6, 8, 9, 10], 'continue_stim_ndxs': [3, 5, 7, 11, 12, 13, 14]},
    '20230506-13-32-08': {'halt_stim_ndxs': [1, 2, 3, 4, 5, 6, 7, 8, 10, 14], 'continue_stim_ndxs': [11, 12, 13]},
    '20230506-14-24-57': {'halt_stim_ndxs': [1, 2, 3, 4, 6, 8, 11, 13], 'continue_stim_ndxs': [5, 7, 10, 12, 14]},
    '20230510-12-53-34': {'halt_stim_ndxs': [2, 4, 10, 11, 12], 'continue_stim_ndxs': [0, 1, 3, 5, 6, 7, 8, 9]},
    '20230510-13-25-46': {'halt_stim_ndxs': [0, 1, 2, 3, 8, 12], 'continue_stim_ndxs': [4, 5, 7, 9, 10, 11, 13]},
    '20230909-16-14-25': {'halt_stim_ndxs': [], 'continue_stim_ndxs': []},
    '20230909-16-48-09': {'halt_stim_ndxs': [5, 12, 15], 'continue_stim_ndxs': [0, 1, 4, 11]},
    '20230921-17-15-33': {'halt_stim_ndxs': [0], 'continue_stim_ndxs': [2, 3, 4, 5, 6]},
    '20230322-21-09-13': {'halt_stim_ndxs': [2, 5, 16, 22], 'continue_stim_ndxs': [1, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 19, 20, 21, 23, 24, 25, 26, 27]},
    '20230322-21-41-10': {'halt_stim_ndxs': [3, 8, 14, 17, 23, 27], 'continue_stim_ndxs': [4, 5, 6, 7, 9, 10, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 24, 25, 26]},
    '20230322-22-12-12': {'halt_stim_ndxs': [13, 19], 'continue_stim_ndxs': [0, 1, 3, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 21, 22, 23, 24, 25, 26, 27, 28, 29]},
    '20230322-22-43-03': {'halt_stim_ndxs': [1, 3, 6, 15, 16, 22, 25, 28, 30, 32, 34], 'continue_stim_ndxs': [0, 4, 5, 7, 8, 9, 12, 13, 14, 16, 17, 18, 19, 21, 24, 27, 29, 31, 33]},
    '20230510-15-49-47': {'halt_stim_ndxs': [1, 7], 'continue_stim_ndxs': [2, 3, 5, 6, 8]},
    '20230510-16-36-46': {'halt_stim_ndxs': [], 'continue_stim_ndxs': [0, 1, 2, 3, 4, 5]},
    '20230604-15-10-44': {'halt_stim_ndxs': [12], 'continue_stim_ndxs': [9, 11, 13, 14, 15, 16, 18, 19]},
    '20230604-15-50-12': {'halt_stim_ndxs': [5], 'continue_stim_ndxs': [4, 11, 18, 19, 21]},
    '20230604-16-22-56': {'halt_stim_ndxs': [1, 5, 9, 11, 18], 'continue_stim_ndxs': [3, 7, 13, 15, 17, 19]},
    '20230604-17-09-01': {'halt_stim_ndxs': [2, 8, 12, 13, 17], 'continue_stim_ndxs': [7, 9, 11, 16, 20]},
    '20230903-18-20-19': {'halt_stim_ndxs': [0, 2, 5, 6, 7, 9], 'continue_stim_ndxs': [3, 4, 8]},
    '20230903-19-07-30': {'halt_stim_ndxs': [0, 1, 4, 10], 'continue_stim_ndxs': [6, 8]},
    '20230904-15-59-40': {'halt_stim_ndxs': [0, 4], 'continue_stim_ndxs': [1, 8]},
    '20230909-14-26-56': {'halt_stim_ndxs': [0, 2, 4, 8, 9, 12, 15, 18], 'continue_stim_ndxs': [6, 11, 17]},
    '20230909-15-40-07': {'halt_stim_ndxs': [9, 13], 'continue_stim_ndxs': [3, 8, 11, 12]},
}


# dorsal_ventral_dict, shared_globals_and_stylization_paper_20250915.py line 417: the manual label of
# the turn after each halt stimulation (D, V, or a 'maybe' D or V), by stimulation index.
DORSAL_VENTRAL = {
    '20221106-21-00-09': {'dorsal_stim_ndxs': [2, 3, 7, 16], 'dorsal_maybe_stim_ndxs': [9], 'ventral_stim_ndxs': [4, 6, 18], 'ventral_maybe_stim_ndxs': [5, 13, 19]},
    '20221106-21-23-19': {'dorsal_stim_ndxs': [], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [5, 12, 17], 'ventral_maybe_stim_ndxs': [1, 11, 20, 27, 29]},
    '20221106-21-47-31': {'dorsal_stim_ndxs': [], 'dorsal_maybe_stim_ndxs': [6, 12, 15, 19], 'ventral_stim_ndxs': [1, 3, 10, 16], 'ventral_maybe_stim_ndxs': [8, 21]},
    '20221215-22-02-55': {'dorsal_stim_ndxs': [1, 4], 'dorsal_maybe_stim_ndxs': [0], 'ventral_stim_ndxs': [7], 'ventral_maybe_stim_ndxs': [5]},
    '20230412-20-15-17': {'dorsal_stim_ndxs': [3, 5, 17], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [11], 'ventral_maybe_stim_ndxs': [15]},
    '20230502-20-05-02': {'dorsal_stim_ndxs': [], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [], 'ventral_maybe_stim_ndxs': []},
    '20230502-20-41-23': {'dorsal_stim_ndxs': [], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [], 'ventral_maybe_stim_ndxs': []},
    '20230506-12-56-00': {'dorsal_stim_ndxs': [4, 9], 'dorsal_maybe_stim_ndxs': [4], 'ventral_stim_ndxs': [1, 2, 6, 8, 10], 'ventral_maybe_stim_ndxs': []},
    '20230506-13-32-08': {'dorsal_stim_ndxs': [], 'dorsal_maybe_stim_ndxs': [6, 14], 'ventral_stim_ndxs': [1, 4, 5, 8], 'ventral_maybe_stim_ndxs': [2, 3, 7, 10]},
    '20230506-14-24-57': {'dorsal_stim_ndxs': [], 'dorsal_maybe_stim_ndxs': [8], 'ventral_stim_ndxs': [1, 6, 11, 13], 'ventral_maybe_stim_ndxs': [2, 3, 4]},
    '20230510-12-53-34': {'dorsal_stim_ndxs': [12], 'dorsal_maybe_stim_ndxs': [2, 4, 12], 'ventral_stim_ndxs': [10], 'ventral_maybe_stim_ndxs': [11]},
    '20230510-13-25-46': {'dorsal_stim_ndxs': [], 'dorsal_maybe_stim_ndxs': [1, 3, 8], 'ventral_stim_ndxs': [0], 'ventral_maybe_stim_ndxs': [2, 12]},
    '20230909-16-14-25': {'dorsal_stim_ndxs': [], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [], 'ventral_maybe_stim_ndxs': []},
    '20230909-16-48-09': {'dorsal_stim_ndxs': [], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [5, 12, 15], 'ventral_maybe_stim_ndxs': []},
    '20230921-17-15-33': {'dorsal_stim_ndxs': [0], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [], 'ventral_maybe_stim_ndxs': []},
    '20230322-21-09-13': {'dorsal_stim_ndxs': [22], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [2, 3, 5, 16], 'ventral_maybe_stim_ndxs': []},
    '20230322-21-41-10': {'dorsal_stim_ndxs': [], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [3, 8, 14, 17, 23, 27], 'ventral_maybe_stim_ndxs': []},
    '20230322-22-12-12': {'dorsal_stim_ndxs': [], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [13], 'ventral_maybe_stim_ndxs': [19]},
    '20230322-22-43-03': {'dorsal_stim_ndxs': [1], 'dorsal_maybe_stim_ndxs': [16, 22, 32, 34], 'ventral_stim_ndxs': [3, 6, 15, 25, 28, 30], 'ventral_maybe_stim_ndxs': []},
    '20230510-15-49-47': {'dorsal_stim_ndxs': [], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [1, 7], 'ventral_maybe_stim_ndxs': []},
    '20230510-16-36-46': {'dorsal_stim_ndxs': [], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [], 'ventral_maybe_stim_ndxs': []},
    '20230604-15-10-44': {'dorsal_stim_ndxs': [12], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [], 'ventral_maybe_stim_ndxs': []},
    '20230604-15-50-12': {'dorsal_stim_ndxs': [], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [5], 'ventral_maybe_stim_ndxs': []},
    '20230604-16-22-56': {'dorsal_stim_ndxs': [1, 5, 9, 11, 18], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [], 'ventral_maybe_stim_ndxs': []},
    '20230604-17-09-01': {'dorsal_stim_ndxs': [2], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [8, 12, 13, 17], 'ventral_maybe_stim_ndxs': []},
    '20230903-18-20-19': {'dorsal_stim_ndxs': [6, 7], 'dorsal_maybe_stim_ndxs': [0, 9], 'ventral_stim_ndxs': [2, 5], 'ventral_maybe_stim_ndxs': []},
    '20230903-19-07-30': {'dorsal_stim_ndxs': [], 'dorsal_maybe_stim_ndxs': [10], 'ventral_stim_ndxs': [0, 1, 4], 'ventral_maybe_stim_ndxs': []},
    '20230904-15-59-40': {'dorsal_stim_ndxs': [4], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [0], 'ventral_maybe_stim_ndxs': []},
    '20230909-14-26-56': {'dorsal_stim_ndxs': [], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [0, 12], 'ventral_maybe_stim_ndxs': [2, 4, 8, 9, 15, 18]},
    '20230909-15-40-07': {'dorsal_stim_ndxs': [], 'dorsal_maybe_stim_ndxs': [], 'ventral_stim_ndxs': [9, 13], 'ventral_maybe_stim_ndxs': []},
}


def manual_turn(rec, ndx):
    """get_stim_response_turn_label: 'D' or 'V' (a 'maybe' label counts, as the code takes its
    first letter), None when the stimulation is not labelled."""
    e = DORSAL_VENTRAL.get(rec, {})
    for lab in ('dorsal', 'ventral', 'dorsal_maybe', 'ventral_maybe'):
        if ndx in e.get(lab + '_stim_ndxs', []):
            return lab[0].upper()
    return None


def strain_of(rec):
    """Strain by the code's recording lists."""
    for name, lst in [('FC121', FC121_recs), ('FC128', FC128_recs), ('FC134', FC134_recs_all),
                      ('FC111', FC111_recs + FC111_20240628)]:
        if rec in lst:
            return name
    return None


def stim_target(rec, ndx):
    for tgt, lst in STIM_TARGETS.get(rec, {}).items():
        if ndx in lst:
            return tgt
    return None


def seed(paper_claim, k=0):
    """Seed of a claim's generator (protocol, author step 3)."""
    return zlib.crc32(paper_claim.encode()) + k


class _State:
    def __setstate__(self, s):
        self.__dict__.update(s)


class _Unpickler(pickle.Unpickler):
    def find_class(self, mod, name):
        if mod == 'wbliveDataClass':
            return type(name, (_State,), {})
        return super().find_class(mod, name)


def zenodo_files():
    r = requests.get(f"https://zenodo.org/api/records/{ZENODO_RECORD}", timeout=60)
    r.raise_for_status()
    return {f['key']: f for f in r.json()['files']}


def _fetch(rec):
    url = f"https://zenodo.org/api/records/{ZENODO_RECORD}/files/{rec}.pkl/content"
    for attempt in range(4):
        try:
            r = requests.get(url, timeout=600)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if attempt == 3:
                raise


def side_near_objective(md):
    """get_worm_side_near_objective: from nose and VNC orientation; default L."""
    ga = md.get('gooey_args', {})
    nose, vnc = ga.get('nose_orientation', 'other'), ga.get('vnc_orientation', 'other')
    return {('right', 'up'): 'L', ('right', 'down'): 'R', ('left', 'up'): 'R',
            ('left', 'down'): 'L'}.get((nose, vnc), 'L')


def slim(o):
    """Reduce a data-class object to what the analyses use."""
    md = o.md
    T = o.dff.shape[0]
    zsize = int(md['gooey_args']['zsize']) if 'zsize' in md.get('gooey_args', {}) else 10
    fps = T / md['frame_time_list'][-1]
    ids = [i if isinstance(i, str) and i not in ('', 'marker') else None for i in o.ID1]
    side = side_near_objective(md)
    ava_id = 'AVA' + side
    ava_ndx = ids.index(ava_id) if ava_id in ids else -1
    has_states = 'tracestate' in md.get('postprocessing', {}) or o.quant_method != 'gcamp-extractor'
    states = (np.asarray(o.tracestates[:, ava_ndx]).astype(int)
              if ava_ndx >= 0 and has_states and o.tracestates is not None else None)
    stims = []
    for k, sp in enumerate(o.stim_param_list or []):
        if 'event' not in sp:
            etype = 'widefield'
        else:
            et = sp['event']['event_type']
            etype = 'widefield' if et == 'full-field-button' else 'localized'
        if sp['stim_off'] / zsize > len(o.timevec):  # get_stim_param_list drops these
            continue
        stims.append(dict(ndx=k, on=sp['stim_on'] // zsize, off=sp['stim_off'] // zsize,
                          etype=etype, raw_on=sp['stim_on']))
    return dict(rec=o.fname_root, T=T, fps=fps, zsize=zsize, ids=ids, side=side,
                dff=np.asarray(o.dff, dtype=np.float64),
                derivs=(np.asarray(o.derivs, dtype=np.float64) if o.derivs is not None else None),
                states=states, stims=stims, notes=md.get('gooey_args', {}).get('experimental_notes'),
                quant_method=o.quant_method, n_stim_md=len(md.get('stim_metadata', {}).get('stim_on_list', [])))


def load_one(rec):
    o = _Unpickler(io.BytesIO(_fetch(rec))).load()
    return slim(o)


def load_all(recs, workers=8):
    with ThreadPoolExecutor(workers) as ex:
        return {d['rec']: d for d in ex.map(load_one, recs)}


def onsets_offsets(states, code):
    """get_state_matched_onsets_offsets: onset = first frame of a run of `code`, offset = first
    frame after it; a run open at either end is dropped."""
    p = (states == code).astype(int)
    on = np.where(np.diff(p) == 1)[0] + 1
    off = np.where(np.diff(p) == -1)[0] + 1
    if len(on) == 0 or len(off) == 0:
        return np.array([], int), np.array([], int)
    if off[0] < on[0]:
        off = off[1:]
    if len(off) and len(on) and off[-1] < on[-1]:
        on = on[:-1]
    n = min(len(on), len(off))
    return on[:n], off[:n]


def rev_epochs(states):
    """REV epochs: a run of rise (2) and/or high (3) frames. Returns (onset, offset, next state code)."""
    rev = np.isin(states, [2, 3]).astype(int)
    on = np.where(np.diff(rev) == 1)[0] + 1
    off = np.where(np.diff(rev) == -1)[0] + 1
    out = []
    for a in on:
        b = off[off > a]
        if len(b) == 0:
            continue
        b = b[0]
        prev = states[a - 1]
        nxt = states[b] if b < len(states) else None
        out.append((a, b, prev, nxt))
    return out


# ---------------------------------------------------------------------------------------------
# Measures

def box(x, w, axis=0):
    """Sliding-average smoothing of width w frames with shrinking windows at the ends (fastsmooth
    type 1, ends=1, in the authors' lib/thirdparty/fastsmooth.py; scipy's nearest-edge box filter
    is used as a standard equivalent, a detail that cannot change a result)."""
    from scipy.ndimage import uniform_filter1d
    w = max(int(w), 1)
    return uniform_filter1d(np.asarray(x, float), size=w, axis=axis, mode='nearest')


def command_projection(d, reading='a', smooth_s=5.0):
    """Command state projection of fig2c-command-projection.

    PCA as analysis_utils.pca_wrapper does it: per-neuron TV-regularized derivatives (the
    pickles' precomputed `derivs`), box-smoothed over `smooth_s` seconds (claim criterion),
    linearly detrended, standard-scaled (USE_STANDARD_SCALER=True by default in pca_wrapper),
    first component. Sign set so that the AVA loading (side near the objective, else either AVA)
    is positive. Reading (a): cumulative sum of the PC1 projection of the derivatives (Kato et al.
    2015). Reading (b): PC1 of the detrended, smoothed dF/F, standard-scaled.
    Returns (projection, loadings) or (None, None) when there is no AVA or no derivatives."""
    from scipy.signal import detrend
    from sklearn.decomposition import PCA
    from sklearn.preprocessing import StandardScaler
    ids = d['ids']
    ava = [i for i, n in enumerate(ids) if n in ('AVA' + d['side'],)] or \
          [i for i, n in enumerate(ids) if n in ('AVAL', 'AVAR')]
    if not ava:
        return None, None
    w = int(round(smooth_s * round(d['fps'], 2)))
    if reading == 'a':
        if d['derivs'] is None:
            return None, None
        X = box(d['derivs'], w)
    else:
        X = box(d['dff'], w)
    X = detrend(X, axis=0)
    X = StandardScaler().fit_transform(X)
    pca = PCA(n_components=1).fit(X)
    load = pca.components_[0].copy()
    proj = X @ load
    if load[ava[0]] < 0:
        load, proj = -load, -proj
    if reading == 'a':
        proj = np.cumsum(proj)
    return proj, load


def minmax(x):
    x = np.asarray(x, float)
    return (x - x.min()) / (x.max() - x.min())


def turn_table(d):
    """One row per turn (fall1 (V) or fall2 (D) run), as figure_supplemental.ipynb cell 2 builds
    it: whether a stimulation began in the preceding high state (fall onset equal to a high
    offset; stim onset within [high onset, high offset])."""
    st = d['states']
    if st is None:
        return []
    hon, hoff = onsets_offsets(st, 3)
    stim_on = [s['on'] for s in d['stims']]
    rows = []
    for code, lab in ((4, 'V'), (5, 'D')):
        on, off = onsets_offsets(st, code)
        for a in on:
            k = np.where(hoff == a)[0]
            stim_high = False
            if len(k):
                h0, h1 = hon[k[0]], hoff[k[0]]
                stim_high = any(h0 <= s <= h1 for s in stim_on)
            rows.append(dict(rec=d['rec'], onset=int(a), turn=lab, stim_in_high=stim_high))
    return rows


def shifted_control(durations, times):
    """Computational control of the Methods (Evaluating the effect of neuron stimulation on global
    state transition) as figure_3.ipynb cell 7 and figure_5.ipynb cell 3 code it: for each
    stimulation at time t into its state, every control state duration >= t, minus t, pooled."""
    durations = np.asarray(durations, float)
    out = [durations[durations >= t] - t for t in times]
    return np.concatenate(out) if out else np.array([])


def state_durations(d, code, min_s=1.0):
    """compute_state_duration_data: durations (s) of complete runs of a state, longer than 1 s."""
    fps = round(d['fps'], 2)
    on, off = onsets_offsets(d['states'], code)
    dur = (off - on) / fps
    return on, off, dur, dur > min_s


def rev_durations_rise_high(d):
    """figure_5.ipynb cell 3: reversals as a 'high' run preceded by a 'rise' run (both > 1 s),
    duration = rise + high, in seconds (frames / unrounded fps)."""
    st = d['states']
    ron, roff, rdur, rok = state_durations(d, 2)
    hon, hoff, hdur, hok = state_durations(d, 3)
    out = []
    for i in np.where(hok)[0]:
        j = np.where((roff == hon[i]) & rok)[0]
        if len(j):
            j = j[0]
            out.append(dict(rise_on=int(ron[j]), high_on=int(hon[i]), high_off=int(hoff[i]),
                            dur_s=((roff[j] - ron[j]) + (hoff[i] - hon[i])) / d['fps']))
    return out


# ---------------------------------------------------------------------------------------------
# Figure 6 model (fig6c-model-nesting): figure_6.ipynb cells 2 to 4 and 7 at commit 98016334,
# ported as written: two Morris-Lecar half-center oscillators (HCOs), Euler integration, an
# Ornstein-Uhlenbeck current into unit 1 of the slow HCO and the coupling k (V1 - V2) of the fast
# HCO. Parameters are the notebook's (cell 4). The Euler loop is compiled with numba, which does not
# change the arithmetic.

from numba import njit


@njit(cache=False)
def _ml_rhs(V1, V2, N1, N2, Iext0, Iext1, IextJ, Cap, phiN, V_slope, g_Syn):
    V_Ca, V_K, V_L, V_Syn = 100e-3, -80e-3, -50e-3, -30e-3
    V_1, V_2, V_3, V_4, V_thresh = 0.0, 15e-3, 0.0, 15e-3, 0.0
    g_K, g_Ca, g_L = 20e-6, 15e-6, 5e-6
    Minf1 = 0.5 * (1 + np.tanh((V1 - V_1) / V_2))
    Ninf1 = 0.5 * (1 + np.tanh((V1 - V_3) / V_4))
    Lambda1 = phiN * np.cosh((V1 - V_3) / (2 * V_4))
    Sinf1 = 0.5 * (1 + np.tanh((V2 - V_thresh) / V_slope))
    Minf2 = 0.5 * (1 + np.tanh((V2 - V_1) / V_2))
    Ninf2 = 0.5 * (1 + np.tanh((V2 - V_3) / V_4))
    Lambda2 = phiN * np.cosh((V2 - V_3) / (2 * V_4))
    Sinf2 = 0.5 * (1 + np.tanh((V1 - V_thresh) / V_slope))
    V1dot = (1 / Cap) * (Iext0 + IextJ - g_L * (V1 - V_L) - g_Ca * Minf1 * (V1 - V_Ca)
                         - g_K * N1 * (V1 - V_K) - g_Syn * Sinf1 * (V1 - V_Syn))
    V2dot = (1 / Cap) * (Iext1 + IextJ - g_L * (V2 - V_L) - g_Ca * Minf2 * (V2 - V_Ca)
                         - g_K * N2 * (V2 - V_K) - g_Syn * Sinf2 * (V2 - V_Syn))
    return V1dot, V2dot, Lambda1 * (Ninf1 - N1), Lambda2 * (Ninf2 - N2)


@njit(cache=False)
def _euler_fast(n, dt, y0):
    """generate_hco_fast: the fast HCO with its fixed parameters."""
    v1 = np.empty(n); v2 = np.empty(n)
    V1, V2, N1, N2 = y0[0], y0[1], y0[2], y0[3]
    v1[0], v2[0] = V1, V2
    for i in range(1, n):
        a, b, c, d = _ml_rhs(V1, V2, N1, N2, 0.1e-6, 0.0, 2.2e-6, 25.1e-6, 0.0181, 16e-3, 60e-6)
        V1 += dt * a; V2 += dt * b; N1 += dt * c; N2 += dt * d
        v1[i], v2[i] = V1, V2
    return v1, v2


@njit(cache=False)
def _euler_slow(iext0_total, dt, y0, IextJ, Cap, phiN, V_slope, g_Syn):
    n = iext0_total.shape[0]
    v1 = np.empty(n)
    V1, V2, N1, N2 = y0[0], y0[1], y0[2], y0[3]
    v1[0] = V1
    for i in range(1, n):
        a, b, c, d = _ml_rhs(V1, V2, N1, N2, iext0_total[i - 1], 0.0, IextJ, Cap, phiN, V_slope, g_Syn)
        V1 += dt * a; V2 += dt * b; N1 += dt * c; N2 += dt * d
        v1[i] = V1
    return v1


@njit(cache=False)
def _ou(dW, n, dt, mu, tau):
    x = np.empty(n)
    x[0] = mu
    theta = 1 / tau
    for i in range(1, n):
        x[i] = x[i - 1] + theta * (mu - x[i - 1]) * dt + dW[i - 1]
    return x


MODEL_PARAMS = dict(dt=0.02, t_end=100000, iext0_mean=0.4, iext0_std=0.1, iext0_tau=8.2,
                    k=4.0, iextJ=0.4, cap=1.1, phiN=0.0021, V_slope=16, g_Syn=30)
MODEL_Y0 = np.array([5e-3, -5e-3, 0.7, 0.06])


def run_model(k, rng, p=MODEL_PARAMS):
    """run_sim of figure_6.ipynb cell 3 with coupling k (hco_fast_amp); the OU noise is drawn from
    `rng` (the notebook used np.random.seed(42); the seed here is the claim's). Returns the slow
    unit's V1 and the fast drive k (v1_fast - v2_fast), both in volts / amperes as coded."""
    dt = p['dt']
    t = np.arange(0, p['t_end'] + dt, dt)
    n = len(t)
    dW = rng.normal(0, 1, n - 1) * (p['iext0_std'] * 1e-6) * np.sqrt(dt)
    iext0 = _ou(dW, n, dt, p['iext0_mean'] * 1e-6, p['iext0_tau'])
    v1f, v2f = _euler_fast(n, dt, MODEL_Y0)
    hco_fast = k * 1e-6 * (v1f - v2f)
    v1 = _euler_slow(iext0 + hco_fast, dt, MODEL_Y0, p['iextJ'] * 1e-6, p['cap'] * 1e-6,
                     p['phiN'], p['V_slope'] * 1e-3, p['g_Syn'] * 1e-6)
    return t, v1, v1f - v2f


def positive_intervals(x, dt):
    """calculate_positive_intervals: durations of runs of x > 0 (a run open at the end counts)."""
    pos = (x > 0).astype(np.int8)
    d = np.diff(np.concatenate([[0], pos, [0]]))
    on, off = np.where(d == 1)[0], np.where(d == -1)[0]
    return (off - on) * dt


def mean_peak_period(x, t):
    """estimate_period: mean interval between peaks of x above 0 (scipy find_peaks)."""
    from scipy.signal import find_peaks
    pk, _ = find_peaks(x, height=0)
    return np.mean(np.diff(t[pk]))


def plusminusone(x):
    """Nonlinear normalization of the Methods (Correlation to linear projection analysis) and
    compute_normalized_trace('plusminusone'): positive values min-max scaled to [0, 1], negative
    values to [-1, 0]."""
    x = np.array(x, float)
    for sgn in (1, -1):
        i = sgn * x > 0
        if i.sum() > 1:
            v = sgn * x[i]
            x[i] = sgn * (v - v.min()) / (v.max() - v.min())
    return x


def headswing_projection(d, reading='methods', smooth_s=5.0, min_fwd_s=4.0):
    """proj(headswing) of fig2f-headswing-complex.

    Methods (Neural time series derivatives and embeddings): from the derivative time series
    (precomputed TV-regularized `derivs`, box-smoothed over 5 s, detrended) subtract the PC1
    reconstruction; keep FWD ('low') segments of at least 4 s (reading 'methods') or, as
    piecewise_pca_wrapper does (variant 'code'), REV plateau ('high') segments over 10 s with their
    first 10 s clipped and stimulation frames plus 10 s removed; detrend each segment, concatenate,
    PCA; project the full residual series on the first component; sign so that SMDV loads negative.
    Returns (projection, residuals, loadings) or (None, None, None)."""
    from scipy.signal import detrend
    from sklearn.decomposition import PCA
    if d['derivs'] is None or d['states'] is None:
        return None, None, None
    ids = d['ids']
    smdv = [i for i, n in enumerate(ids) if n == 'SMDV' + d['side']] or \
           [i for i, n in enumerate(ids) if n in ('SMDVL', 'SMDVR')]
    if not smdv:
        return None, None, None
    fps = round(d['fps'], 2)
    X = detrend(box(d['derivs'], int(round(smooth_s * fps))), axis=0)
    p1 = PCA(n_components=1).fit(X)
    R = X - p1.inverse_transform(p1.transform(X))
    st = d['states']
    segs = []
    if reading == 'methods':
        on, off = onsets_offsets(st, 1)
        segs = [(a, b) for a, b in zip(on, off) if (b - a) / fps >= min_fwd_s]
    else:
        on, off = onsets_offsets(st, 3)
        bad = np.zeros(len(st), bool)
        for s in d['stims']:
            bad[s['on']:min(len(st), s['off'] + int(10 * fps))] = True
        for a, b in zip(on, off):
            if (b - a) / fps > 10:
                idx = np.arange(a + int(10 * fps), b)
                idx = idx[~bad[idx]]
                if len(idx) > 2:
                    segs.append(idx)
    if not segs:
        return None, None, None
    parts = [detrend(R[a:b], axis=0) for a, b in segs] if reading == 'methods' else \
            [detrend(R[idx], axis=0) for idx in segs]
    p2 = PCA(n_components=1).fit(np.concatenate(parts))
    load = p2.components_[0].copy()
    proj = (R - p2.mean_) @ load
    if load[smdv[0]] > 0:
        load, proj = -load, -proj
    return proj, R, load


def phase_from_extrema(x, sigma, prominence=0.05):
    """Phase of the Methods (Proj(command) ramping and phase analysis): Gaussian smoothing, peaks and
    valleys by scipy.signal.find_peaks, linear interpolation between them, peak = 0, valley = pi
    (claim fig3h-phase-biases-turn). The signal is min-max scaled before find_peaks so that the
    prominence 0.05 of fig2j-period-nesting applies; frames outside the first and last extremum
    are NaN."""
    from scipy.ndimage import gaussian_filter1d
    from scipy.signal import find_peaks
    y = minmax(gaussian_filter1d(np.asarray(x, float), sigma))
    pk, _ = find_peaks(y, prominence=prominence)
    vl, _ = find_peaks(-y, prominence=prominence)
    ev = sorted([(i, 0.0) for i in pk] + [(i, np.pi) for i in vl])
    ph = np.full(len(y), np.nan)
    for (i0, p0), (i1, p1) in zip(ev[:-1], ev[1:]):
        if p0 == p1:
            continue  # two peaks or two valleys in a row: leave the gap undefined
        target = p1 if p1 > p0 else 2 * np.pi
        ph[i0:i1] = p0 + (target - p0) * (np.arange(i0, i1) - i0) / (i1 - i0)
    return np.mod(ph, 2 * np.pi)


def butter_lp(x, fps, highcut=0.1):
    """Second-order Butterworth low-pass (lib/wbliveDataClass.py, smooth_type 'butter_lp')."""
    from scipy.signal import butter, sosfilt
    sos = butter(2, highcut / (0.5 * fps), btype='lowpass', output='sos')
    return sosfilt(sos, np.asarray(x, float))


def nesting_ratios(cmd, hs, fps, sigma_cmd0=20, sigma_hs0=8, prominence=0.05, fps_fast=3.125):
    """Period nesting of fig2j-period-nesting, reading (a), as figure_2.ipynb cell 11 codes it.
    Both traces are min-max scaled (an assumption: the code's traces are the unpublished
    20250201_projections_df.csv, whose scale is not known, and prominence 0.05 needs a scale),
    Gaussian-smoothed with sigma 20 (command) and 8 (headswing) frames divided by the rounded ratio
    of the fastest frame rate to this one; peaks by find_peaks(prominence=0.05); first and last
    peaks dropped; for each pair of consecutive command peaks, the interval divided by the mean
    interval of the headswing peaks inside it plus the one before. Returns a list of
    (ratio, command interval, mean headswing interval, n headswing peaks, command peak frame)."""
    from scipy.ndimage import gaussian_filter1d
    from scipy.signal import find_peaks
    f = np.rint(fps_fast / fps)
    pc = find_peaks(gaussian_filter1d(minmax(cmd), sigma_cmd0 / f), prominence=prominence)[0][1:-1]
    ph = find_peaks(gaussian_filter1d(minmax(hs), sigma_hs0 / f), prominence=prominence)[0][1:-1]
    out = []
    for i in range(1, len(pc)):
        a, b = pc[i - 1], pc[i]
        nested = ph[(ph > a) & (ph < b)]
        before = ph[ph < a]
        if len(before):
            nested = np.concatenate([[before[-1]], nested])
        if len(nested) > 0:
            m = np.nanmean(np.diff(nested)) if len(nested) > 1 else np.nan
            out.append((((b - a) / m) if np.isfinite(m) else np.nan, b - a, m, len(nested), b))
    return out


# ---------------------------------------------------------------------------------------------
# Sine fits of Figure 4 (claims fig4bc to fig4jk). The fitting code is not published; the Methods
# (Sinusoid fitting) give the form A_i sin(w t + phi), one amplitude per trace, Nelder-Mead, initial
# w = 0.18 and phi = pi, on box-smoothed TV-regularized derivatives of SMDVL, SMDVR, SMDDL, SMDDR, RIVL,
# RIVR and proj(headswing). Here the amplitudes are solved by least squares for each (w, phi) inside a
# Nelder-Mead search over (w, phi), which reaches the same optimum as the joint search (a standard
# reformulation); each trace segment is scaled by its maximum absolute value (the Methods normalize
# curves to [-1, 1]); time is in seconds from REV onset ("continuous time coordinates"); by the
# Figure 4A convention the dorsal loadings (proj(headswing) and SMDD) are made positive by flipping all
# amplitudes and adding pi to phi.

FIT_IDS = ['SMDVL', 'SMDVR', 'SMDDL', 'SMDDR', 'RIVL', 'RIVR']
W0 = 0.18


def fit_sine(Y, t, wlo, whi):
    """Y: traces x frames. Returns dict(w, phi, A, ev (per trace R^2 of the sine), ev_lin (per trace
    R^2 of a straight line), at_bound)."""
    from scipy.optimize import minimize
    Y = np.asarray(Y, float)

    def amps(w, phi):
        s = np.sin(w * t + phi)
        den = (s * s).sum()
        return (Y @ s) / den if den > 0 else np.zeros(len(Y)), s

    def cost(p):
        A, s = amps(p[0], p[1])
        return ((Y - np.outer(A, s)) ** 2).sum()

    best = None
    for phi0 in (np.pi, np.pi / 2, 3 * np.pi / 2, 0.0):
        r = minimize(cost, x0=[W0, phi0], method='Nelder-Mead', bounds=[(wlo, whi), (-10, 20)],
                     options=dict(xatol=1e-5, fatol=1e-8, maxiter=4000))
        if best is None or r.fun < best.fun:
            best = r
    w, phi = best.x
    A, s = amps(w, phi)
    if A[0] < 0:  # proj(headswing), dorsal-associated, first
        A, phi = -A, phi + np.pi
        s = np.sin(w * t + phi)
    fit = np.outer(A, s)
    ss_tot = ((Y - Y.mean(1, keepdims=True)) ** 2).sum(1)
    ev = 1 - ((Y - fit) ** 2).sum(1) / ss_tot
    X = np.c_[np.ones_like(t), t]
    lin = X @ np.linalg.lstsq(X, Y.T, rcond=None)[0]
    ev_lin = 1 - ((Y - lin.T) ** 2).sum(1) / ss_tot
    at_bound = bool(np.isclose(w, wlo, rtol=1e-3) or np.isclose(w, whi, rtol=1e-3))
    return dict(w=w, phi=np.mod(phi, 2 * np.pi), A=A, ev=ev, ev_lin=ev_lin, at_bound=at_bound)


def sine_trials(d, hs, smooth_s=9.0, turn_frames=10, scale='segment'):
    """One row per REV with a preceding FWD state in a recording: the FWD window (the low run plus the
    last 10 frames of the turn before it), the REV, its two halves, fitted as in fit_sine. Traces are
    proj(headswing) first, then the FIT_IDS present in the recording. scale='segment' scales each trace
    segment to a maximum absolute value of 1 (for frequency and phase); scale='recording' scales each
    trace by its maximum over the recording, so that amplitudes compare across segments (an assumption:
    the paper's 'rescaled' fits for amplitude are not described further)."""
    fps = round(d['fps'], 2)
    w = int(round(smooth_s * fps))
    ids = d['ids']
    cols = [hs] + [d['derivs'][:, ids.index(n)] for n in FIT_IDS if n in ids]
    names = ['proj(headswing)'] + [n for n in FIT_IDS if n in ids]
    X = np.array([box(box(c, w), w) for c in cols])
    if scale == 'recording':
        X = X / np.abs(X).max(1, keepdims=True)
    st = d['states']
    out = []
    for a, b, prev, nxt in rev_epochs(st):
        if prev != 1 or nxt not in (4, 5):
            continue
        p0 = a - 1
        while p0 > 0 and st[p0 - 1] == 1:
            p0 -= 1
        if p0 > 0 and st[p0 - 1] in (4, 5):
            p0 = max(0, p0 - turn_frames)
        row = dict(rec=d['rec'], rev_on=a, rev_off=b, rev_dur=(b - a) / d['fps'], fwd_dur=(a - p0) / d['fps'],
                   turn={4: 'V', 5: 'D'}[nxt], names=names)
        mid = (a + b) // 2
        for seg, (f0, f1, lo, hi) in dict(fwd=(p0, a, 0.5, 2.5), rev=(a, b, 0.5, 2.5),
                                           front=(a, mid, 0.25, 3.0), back=(mid, b, 0.25, 3.0)).items():
            if f1 - f0 < 5:
                row[seg] = None
                continue
            Y = X[:, f0:f1]
            if scale == 'segment':
                Y = Y / np.abs(Y).max(1, keepdims=True)
            row[seg] = fit_sine(Y, (np.arange(f0, f1) - a) / d['fps'], lo * W0, hi * W0)
        out.append(row)
    return out
