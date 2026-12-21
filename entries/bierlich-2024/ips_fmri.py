"""Loading and group-level statistics for the OSF project cw7n4 (Bierlich et al. 2024).

Bierlich, Scheel, Traiger, Keeser, Tepest, Georgescu, Koehler, Plank & Falter-Wagner (2024),
Human Brain Mapping, doi:10.1002/hbm.70052. The project holds, for the 51 analysed participants,
the FSL FEAT subject-level contrast maps (copes) in MNI152NLin6Asym space on a 2 mm grid, the
subject brain masks, the paper's design files and ROI mask, the deposited randomise outputs, the
preprocessed naturalness ratings, and (in the folder of a companion study, Bierlich, Scheel, et
al.) the IPS each participant produced in a conversation task. No raw MRI, demographic or
questionnaire data are deposited (Data/README.txt).

Every file is streamed from OSF Storage at the version pinned in `MANIFEST` (taken from the
registry's target list, targets/osf.json, built when the project was last modified
2026-11-05T08:54:19), read into memory with fsspec given the file's size, and its SHA-256 is
checked. Nothing is written to disk.

Where the parameters come from:

- Group-level tests reimplement FSL randomise as the paper's scripts call it
  (Scripts/.../group-level/hyp/3c_*, exp/sync/4c_*, ctrl/6c_*, exp/dyad-type/5c_*; claims
  file header): GLM t statistic, 5000 permutations (sign flips for a one-sample test, which is
  what randomise does for a design of ones or -1; random relabelling of rows for the two-group
  design sync.mat), the unpermuted labelling counted as the first permutation, cluster-mass
  inference with a cluster-forming threshold of t > 3.1 (-C 3.1), and family-wise corrected
  p = share of permutations whose maximum cluster mass reaches the observed mass. These come
  from the claims' criteria, which cite the scripts.
- Cluster mass is the sum of the t values of the cluster's voxels, and clusters are formed with
  26-connectivity. Both are what FSL randomise does (randomise.cc, cluster mass statistic; FSL
  cluster tools use 26 neighbours); the paper does not state them, so they are a standard
  choice that follows the software the paper used.
- TFCE (randomise -T) uses FSL's defaults, H = 2, E = 0.5, 6-connectivity, 100 height steps of
  max/100 (claim tfce-cluster-leakage: "default parameters as no others are given").
- Cluster tables follow 4d_get_randomise_output_*.bash: corrected p map thresholded, here
  at p < 0.05 as the claims' criteria say (the scripts' fslmaths -thr 0.95 keeps p <= 0.05;
  no corrected p in these tests equals 0.05 exactly), multiplied by the raw t map, clusters of the non-zero voxels (FSL `cluster`,
  26-connectivity), with the maximum t and its coordinate, and local maxima (voxels not
  exceeded by any of their 26 neighbours in the cluster; up to 6 per cluster, FSL cluster's
  default --num). Coordinates are MNI mm from each file's affine.
- Matching a reported cluster to a found one follows detail C of the claims file.
- The seed of each permutation test is the claim's seed (registry rule); randomise's own seed
  is not reproducible here (claims file, detail S).
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")  # one thread per process: the tests run in 4 processes

import gzip
import hashlib
import io
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import fsspec
import nibabel as nib
import numpy as np
import pandas as pd
from numba import njit
from scipy import ndimage

OSF_PROJECT = "cw7n4"
PUBLISHED_VERSION = "2026-11-05T08:54:19.121750"
PAPER_KEY = "bierlich-2024"
CONVERSATION_CSV = ("Attenuated behavioral interpersonal synchrony in autistic adults is not "
                    "explained by perception of timing/data-for-analysis.csv")

# (path below the paper's folder, download address, version, size in bytes, sha256)
MANIFEST = [
    ('Attenuated behavioral interpersonal synchrony in autistic adults is not explained by perception of timing/data-for-analysis.csv', 'https://osf.io/download/nzxuy/', 1, 8763, 'a62c334b84012f99fb776e32ceb7e6162e7f7b5f3bfef24bd94764d71da475ba'),
    ('Attenuated behavioral interpersonal synchrony in autistic adults is not explained by perception of timing/conv_brms.R', 'https://osf.io/download/txgms/', 1, 33727, 'b94997f72d6639249741941ba940d7011122c45aec27d9f159c70778a04494fb'),
    ('Neural processing of social reciprocity in autism/Data/behavioral/rapport_preprocessed.csv', 'https://osf.io/download/b2t37/', 1, 4143, '9e3126cf0884b54785a1104182ab64808fe21e94fc4503ec4205fc3cca4b6b87'),
    ('Neural processing of social reciprocity in autism/Data/behavioral/perceived-synchrony_preprocessed.csv', 'https://osf.io/download/zd6bk/', 1, 3698, '7549b5cbf85f65c77784beab2ef5a49eaa334ab34888be6f7f13c535b82b2bb1'),
    ('Data/behavioral/mod_full_IDint.rds', 'https://osf.io/download/65c5fbea9b32ca0da697f2a7/', 1, 8074749, '9a1508422b0a407bbef047e08029be10234197c8bffc146f8b606a689403facd'),
    ('Data/README.txt', 'https://osf.io/download/qjhuk/', 1, 276, '77cc6a2cb6128b76cf9aef2bd60098e9a5704c2bf166bc4aeab3ba6f8f0aaaa1'),
    ('Data/behavioral/obs_rating_preprocessed.csv', 'https://osf.io/download/ys8cq/', 1, 232410, 'eea371785eee3e615cc22b8b6cff84219aa7cf0fbb2356cde94a3d14ab5218cb'),
    ('Data/fMRI/group-level-stat-maps/README.txt', 'https://osf.io/download/wj3a4/', 1, 677, 'bb7bb5340db6cba86a090ae831330ec089ac3c9b95d3b75a3330a2057119b260'),
    ('Data/fMRI/group-level-stat-maps/ctrl/cope2/group-mean_output-summary/cluster-summary_corrp1.txt', 'https://osf.io/download/65c5fe791a30ef0d5fc33e9d/', 1, 305, '24bd4c88581ccf9d0f42119d439886e3576b3b64f60854235b8a63c8b415217b'),
    ('Data/fMRI/group-level-stat-maps/ctrl/cope2/group-mean_output-summary/randomise-output_local-max.txt', 'https://osf.io/download/65c5fe783280d80cdfa3ad59/', 1, 374, '9bb5bc9b0466ef0c261a5b05b901b3c20d7f84274be03c161a3f50b114cde13b'),
    ('Data/fMRI/group-level-stat-maps/ctrl/cope2/group-mean_output-summary/randomise_output_all.txt', 'https://osf.io/download/65c5fe7c9b32ca0db197ee95/', 1, 272, 'e6e239e49406a17898404eeb57a6a3d85ce8f220eac1cb29af1b717b3b8756d9'),
    ('Data/fMRI/group-level-stat-maps/ctrl/cope2/output_clusterm_corrp_tstat1.nii.gz', 'https://osf.io/download/65c5fe6d35be200d61a506cb/', 1, 10700, '2704678918d7f186397068e70d6dfae9a2206b8482ce169c25b7b0e49978b2e3'),
    ('Data/fMRI/group-level-stat-maps/ctrl/cope2/output_tstat1.nii.gz', 'https://osf.io/download/65c5fe6c435c450ccada78fe/', 1, 975937, 'd45a0eff031aa7630837d3470e470d812efd1058c34377f70e3675f002d72b4a'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/ostt/cope3/group-mean_output-summary/cluster-summary_corrp1.txt', 'https://osf.io/download/65c5ffae35be200d6fa5018e/', 1, 125, 'a17392317c41223124eb3ba22cc3e7957dd894f7d7894d66004952ae53454dc4'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/ostt/cope3/group-mean_output-summary/randomise-output_local-max.txt', 'https://osf.io/download/65c5ffae9b32ca0da697f497/', 1, 27, '8a64a6a8a5f29b71c33f88f9c4440da4924dc71de6b67976a48736f0af8ba891'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/ostt/cope3/group-mean_output-summary/randomise_output_all.txt', 'https://osf.io/download/65c5ffb0435c450cd8da7500/', 1, 97, '5f6bf965ef7ef5b230b14612da044542d486d4eaf6cc2b305a15e6021b31e3f0'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/ostt/cope3/output_tfce_corrp_tstat1.nii.gz', 'https://osf.io/download/65c5ffa61a30ef0d56c34a80/', 1, 174679, '7216190c221a1b2fe7fd4ec68de238b5e3e7889a1241daf5a62ca1c95a89f344'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/ostt/cope3/output_tstat1.nii.gz', 'https://osf.io/download/65c5ffa63280d80cdaa3b28b/', 1, 985439, 'f1bc97326f68f0821aa147bb48977d59d6e5d48889b6d9980c62fd9b56bba553'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/ostt/cope4/group-mean_output-summary/cluster-summary_corrp1.txt', 'https://osf.io/download/65c5ffcc435c450cd0da8092/', 1, 125, 'a17392317c41223124eb3ba22cc3e7957dd894f7d7894d66004952ae53454dc4'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/ostt/cope4/group-mean_output-summary/randomise-output_local-max.txt', 'https://osf.io/download/65c5ffcc9b32ca0dac97f13d/', 1, 27, '8a64a6a8a5f29b71c33f88f9c4440da4924dc71de6b67976a48736f0af8ba891'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/ostt/cope4/group-mean_output-summary/randomise_output_all.txt', 'https://osf.io/download/65c5ffcf9b32ca0da197f548/', 1, 97, '5f6bf965ef7ef5b230b14612da044542d486d4eaf6cc2b305a15e6021b31e3f0'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/ostt/cope4/output_tfce_corrp_tstat1.nii.gz', 'https://osf.io/download/65c5ffd33280d80ce0a3af07/', 1, 110483, 'ee8c89b1e1a16515d19bd6a07f26dfbabc3c985cb27f6dde359c0f5598064f19'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/ostt/cope4/output_tstat1.nii.gz', 'https://osf.io/download/65c5ffd31a30ef0d5fc33f8c/', 1, 985440, '5ebb1417edd98c006d33c2277d1f179645a9de97a0170856b07500ddc5227d9a'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output-summary/ASD-TD/cluster-summary_corrp1.txt', 'https://osf.io/download/65c600c83280d80ce0a3afea/', 1, 125, 'a17392317c41223124eb3ba22cc3e7957dd894f7d7894d66004952ae53454dc4'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output-summary/ASD-TD/randomise-output_local-max.txt', 'https://osf.io/download/65c600c935be200d6fa502b2/', 1, 27, '8a64a6a8a5f29b71c33f88f9c4440da4924dc71de6b67976a48736f0af8ba891'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output-summary/ASD-TD/randomise_output_all.txt', 'https://osf.io/download/2hf3t/', 1, 97, '5f6bf965ef7ef5b230b14612da044542d486d4eaf6cc2b305a15e6021b31e3f0'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output-summary/TD-ASD/cluster-summary_corrp1.txt', 'https://osf.io/download/65c600d535be200d68a5002b/', 1, 125, 'a17392317c41223124eb3ba22cc3e7957dd894f7d7894d66004952ae53454dc4'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output-summary/TD-ASD/randomise-output_local-max.txt', 'https://osf.io/download/65c600d71a30ef0d5fc3406c/', 1, 27, '8a64a6a8a5f29b71c33f88f9c4440da4924dc71de6b67976a48736f0af8ba891'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output-summary/TD-ASD/randomise_output_all.txt', 'https://osf.io/download/65c600d61a30ef0d68c33d19/', 1, 97, '5f6bf965ef7ef5b230b14612da044542d486d4eaf6cc2b305a15e6021b31e3f0'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output_tfce_corrp_tstat1.nii.gz', 'https://osf.io/download/65c600a31a30ef0d5fc34050/', 1, 115950, '24f3e473ab9fb269235418376ffcf9752f3a705c8ce59587df321ec1269a62f4'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output_tfce_corrp_tstat2.nii.gz', 'https://osf.io/download/65c600a19b32ca0da197f575/', 1, 111767, 'f312dc804e24b6300f1938ceefc4fe57e1671692565c366a6557fa23ae137868'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output_tstat1.nii.gz', 'https://osf.io/download/65c600a235be200d6ea500e3/', 1, 854811, 'ea19905cb58c2fb160650cf2ef69d4356a8795e2549556fd09e0087559bbd186'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output_tstat2.nii.gz', 'https://osf.io/download/65c600a33280d80cdfa3aebf/', 1, 854815, '0b1c0cb947d0a806ee1430095c452ccc3abd8a5737a13fa1422093db42a98277'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope4/output-summary/ASD-TD/cluster-summary_corrp1.txt', 'https://osf.io/download/vfs3a/', 1, 125, 'a17392317c41223124eb3ba22cc3e7957dd894f7d7894d66004952ae53454dc4'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope4/output-summary/ASD-TD/randomise-output_local-max.txt', 'https://osf.io/download/65c6015235be200d6ea50168/', 1, 27, '8a64a6a8a5f29b71c33f88f9c4440da4924dc71de6b67976a48736f0af8ba891'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope4/output-summary/ASD-TD/randomise_output_all.txt', 'https://osf.io/download/65c60151435c450cd7da758f/', 1, 97, '5f6bf965ef7ef5b230b14612da044542d486d4eaf6cc2b305a15e6021b31e3f0'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope4/output-summary/TD-ASD/cluster-summary_corrp1.txt', 'https://osf.io/download/65c601581a30ef0d64c33f08/', 1, 125, 'a17392317c41223124eb3ba22cc3e7957dd894f7d7894d66004952ae53454dc4'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope4/output-summary/TD-ASD/randomise-output_local-max.txt', 'https://osf.io/download/y7rf3/', 1, 27, '8a64a6a8a5f29b71c33f88f9c4440da4924dc71de6b67976a48736f0af8ba891'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope4/output-summary/TD-ASD/randomise_output_all.txt', 'https://osf.io/download/65c60159435c450cd7da7599/', 1, 97, '5f6bf965ef7ef5b230b14612da044542d486d4eaf6cc2b305a15e6021b31e3f0'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope4/output_tfce_corrp_tstat1.nii.gz', 'https://osf.io/download/65c601393280d80cdfa3af29/', 1, 107691, '7d1b8ad17bcf12893c0e43301c651dc038b0ebc1d92120b587cc797b11dbff16'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope4/output_tfce_corrp_tstat2.nii.gz', 'https://osf.io/download/65c601393280d80ce0a3b058/', 1, 116741, '7d442f18f94345c6787b139eb18ff619a38fd62a2d098cd335df7b56c8f4710b'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope4/output_tstat1.nii.gz', 'https://osf.io/download/65c601379b32ca0db197f14f/', 1, 854815, '0b1c0cb947d0a806ee1430095c452ccc3abd8a5737a13fa1422093db42a98277'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope4/output_tstat2.nii.gz', 'https://osf.io/download/65c6013735be200d6fa50321/', 1, 854811, 'ea19905cb58c2fb160650cf2ef69d4356a8795e2549556fd09e0087559bbd186'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/ostt/cope1/group-mean_output-summary/cluster-summary_corrp1.txt', 'https://osf.io/download/65c601b93280d80ce0a3b0e3/', 1, 447, '41be07cdea82b49fe2fdf87cc82789657622fc2881828d1b080633b713b8ff7e'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/ostt/cope1/group-mean_output-summary/randomise-output_local-max.txt', 'https://osf.io/download/65c601b935be200d6ea501a9/', 1, 835, '1e8f32fae9ec0874d719057876c99354fcf2c930ecea93c6c83003a2b06ce350'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/ostt/cope1/group-mean_output-summary/randomise_output_all.txt', 'https://osf.io/download/65c601b83280d80cdfa3af8e/', 1, 409, '0d4d079de46c8b2050674484d1a858e7a44a181293544b6a1155568f6591ad84'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/ostt/cope1/output_clusterm_corrp_tstat1.nii.gz', 'https://osf.io/download/65c601c9435c450cd7da75ed/', 1, 13109, 'b99e1b437bd0def58879e94873036d62b8efbf488806645be6d6be34db763174'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/ostt/cope1/output_tstat1.nii.gz', 'https://osf.io/download/65c601ca1a30ef0d64c33f60/', 1, 974779, '1f3461380aaf6120a4bea59d970751d7af55c920d03c37f1db2944e5fb9ff24c'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope1/output-summary/ASD-TD/cluster-summary_corrp1.txt', 'https://osf.io/download/65c6022c1a30ef0d68c33e86/', 1, 125, 'a17392317c41223124eb3ba22cc3e7957dd894f7d7894d66004952ae53454dc4'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope1/output-summary/ASD-TD/randomise-output_local-max.txt', 'https://osf.io/download/65c6022d35be200d6fa50442/', 1, 27, '8a64a6a8a5f29b71c33f88f9c4440da4924dc71de6b67976a48736f0af8ba891'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope1/output-summary/ASD-TD/randomise_output_all.txt', 'https://osf.io/download/65c6022e1a30ef0d64c33fbe/', 1, 97, '5f6bf965ef7ef5b230b14612da044542d486d4eaf6cc2b305a15e6021b31e3f0'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope1/output-summary/TD-ASD/cluster-summary_corrp1.txt', 'https://osf.io/download/65c602333280d80ce0a3b16f/', 1, 125, 'a17392317c41223124eb3ba22cc3e7957dd894f7d7894d66004952ae53454dc4'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope1/output-summary/TD-ASD/randomise-output_local-max.txt', 'https://osf.io/download/65c602311a30ef0d56c34b99/', 1, 27, '8a64a6a8a5f29b71c33f88f9c4440da4924dc71de6b67976a48736f0af8ba891'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope1/output-summary/TD-ASD/randomise_output_all.txt', 'https://osf.io/download/65c60232435c450cd8da779a/', 1, 97, '5f6bf965ef7ef5b230b14612da044542d486d4eaf6cc2b305a15e6021b31e3f0'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope1/output_clusterm_corrp_tstat1.nii.gz', 'https://osf.io/download/65c6021f9b32ca0db197f26f/', 1, 3758, '4f54385c7fba2ca082a40eca12e150f75b9758b1fa4d7b099f37482966e6998b'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope1/output_clusterm_corrp_tstat2.nii.gz', 'https://osf.io/download/65c6021e435c450ccfda7ce0/', 1, 3943, 'ce78dfcddde5fcd684c7afaedd55667a1fa20e62c112f5e817fbc8ecc80dba59'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope1/output_tstat1.nii.gz', 'https://osf.io/download/65c602229b32ca0da197f5aa/', 1, 854639, 'd7982665de7b47073b891955b0b949eae2b58d7f089d553676180ef9efe6f88a'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope1/output_tstat2.nii.gz', 'https://osf.io/download/65c60221435c450cd8da7788/', 1, 854629, '58f0901886600dc44eddcec00bd8dc0b11f879e377c2fc3d3828804d65c80c12'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope2/output-summary/ASD-TD/cluster-summary_corrp1.txt', 'https://osf.io/download/65c6025c35be200d68a50091/', 1, 125, 'a17392317c41223124eb3ba22cc3e7957dd894f7d7894d66004952ae53454dc4'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope2/output-summary/ASD-TD/randomise-output_local-max.txt', 'https://osf.io/download/65c6025b1a30ef0d64c33fec/', 1, 27, '8a64a6a8a5f29b71c33f88f9c4440da4924dc71de6b67976a48736f0af8ba891'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope2/output-summary/ASD-TD/randomise_output_all.txt', 'https://osf.io/download/65c6025b35be200d6fa50475/', 1, 97, '5f6bf965ef7ef5b230b14612da044542d486d4eaf6cc2b305a15e6021b31e3f0'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope2/output-summary/TD-ASD/cluster-summary_corrp1.txt', 'https://osf.io/download/65c602649b32ca0dac97f34f/', 1, 161, '2e7eb2d736e3cfb863468dbfea680f2f311e21cc9fa6ad2e6043d5e7aa213a00'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope2/output-summary/TD-ASD/randomise-output_local-max.txt', 'https://osf.io/download/5gtfd/', 1, 59, 'c363df91067c4369afc570a52aa608632f5cd7e226f8bec08df510c6e881eadd'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope2/output-summary/TD-ASD/randomise_output_all.txt', 'https://osf.io/download/65c602663280d80ce0a3b1a4/', 1, 132, '8e817187440edf3cae23afa7def99cac21715bd5c8250449558fa5c25fd9ec18'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope2/output_clusterm_corrp_tstat1.nii.gz', 'https://osf.io/download/65c60251435c450ccfda7cf1/', 1, 6139, '0b19f924318d4e2310f19c724099647cb869a617d0faf3e54ed0d096d521fc2e'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope2/output_clusterm_corrp_tstat2.nii.gz', 'https://osf.io/download/65c6025135be200d6fa50467/', 1, 4010, '5892cf1a0a8c7aa1870b88d9206998154af612a0c59afdbe6c914bb8a28ac368'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope2/output_tstat1.nii.gz', 'https://osf.io/download/65c6024e35be200d6fa50460/', 1, 853573, 'da610d45944916ac5dacde4b354bbdfe33447c88c6f64d5b40b069767c49df0a'),
    ('Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope2/output_tstat2.nii.gz', 'https://osf.io/download/65c602511a30ef0d64c33fe6/', 1, 853526, '27c177d51fbf6e825d0a4b265a4deb3d9950c9ad283c3aca5bb9a782269180c4'),
    ('Data/fMRI/group-level-stat-maps/hyp/ostt/cope1/group-mean_output-summary/cluster-summary_corrp1.txt', 'https://osf.io/download/65c602b31a30ef0d56c34bbc/', 1, 477, '103396b24e6a2481b69fec0bee5c94afe0184f82876a4c90bc2ad6f759f2e16c'),
    ('Data/fMRI/group-level-stat-maps/hyp/ostt/cope1/group-mean_output-summary/randomise-output_local-max.txt', 'https://osf.io/download/65c602b335be200d6ea5027a/', 1, 793, '03576e450a52817d2c54e06258f5c16a16b1b037e2710fd3037e0d40d3a39269'),
    ('Data/fMRI/group-level-stat-maps/hyp/ostt/cope1/group-mean_output-summary/randomise_output_all.txt', 'https://osf.io/download/65c602b435be200d6fa504e9/', 1, 442, 'd799f007d30124a4df0e3c3544d19db2e62f29bcc06f665cde42d722f78d43dd'),
    ('Data/fMRI/group-level-stat-maps/hyp/ostt/cope1/output_clusterm_corrp_tstat1.nii.gz', 'https://osf.io/download/65c602a835be200d6ea5026d/', 1, 9238, 'e8cacb8288655dcda37f11185b76392f250e45a5ec2fa2ceb068f389e9cd8dfe'),
    ('Data/fMRI/group-level-stat-maps/hyp/ostt/cope1/output_tstat1.nii.gz', 'https://osf.io/download/65c602a735be200d6fa504d3/', 1, 217271, 'c058a6a10cbe12edb9a2bc1766c20f39e65cd55bda0b874358f4384116d7c113'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope1/output-summary/ASD-TD/cluster-summary_corrp1.txt', 'https://osf.io/download/65c60324435c450cd7da770f/', 1, 125, 'a17392317c41223124eb3ba22cc3e7957dd894f7d7894d66004952ae53454dc4'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope1/output-summary/ASD-TD/randomise-output_local-max.txt', 'https://osf.io/download/65c603233280d80ce0a3b240/', 1, 27, '8a64a6a8a5f29b71c33f88f9c4440da4924dc71de6b67976a48736f0af8ba891'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope1/output-summary/ASD-TD/randomise_output_all.txt', 'https://osf.io/download/65c603219b32ca0da797fa3e/', 1, 97, '5f6bf965ef7ef5b230b14612da044542d486d4eaf6cc2b305a15e6021b31e3f0'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope1/output-summary/TD-ASD/cluster-summary_corrp1.txt', 'https://osf.io/download/65c603289b32ca0db197f358/', 1, 125, 'a17392317c41223124eb3ba22cc3e7957dd894f7d7894d66004952ae53454dc4'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope1/output-summary/TD-ASD/randomise-output_local-max.txt', 'https://osf.io/download/65c6032b3280d80cdaa3b42e/', 1, 27, '8a64a6a8a5f29b71c33f88f9c4440da4924dc71de6b67976a48736f0af8ba891'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope1/output-summary/TD-ASD/randomise_output_all.txt', 'https://osf.io/download/65c603283280d80ce0a3b24c/', 1, 97, '5f6bf965ef7ef5b230b14612da044542d486d4eaf6cc2b305a15e6021b31e3f0'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope1/output_clusterm_corrp_tstat1.nii.gz', 'https://osf.io/download/65c603151a30ef0d64c340a1/', 1, 3648, '9c6113eeaa143758c544b77ec6469629f91acc37876ccc6d9a7c6c9bf7b2fb58'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope1/output_clusterm_corrp_tstat2.nii.gz', 'https://osf.io/download/65c6031635be200d69a5025f/', 1, 3695, '05287df5f6306d45e97b9104a5e29a2a51568daf3c79ddbbf3e505e0fa79917a'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope1/output_tstat1.nii.gz', 'https://osf.io/download/65c60315435c450cd0da8249/', 1, 223340, '24cfff3e16b72e6da2c01fe98f0e9f35513fc22ad86e59602db7c8473c0d0d0c'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope1/output_tstat2.nii.gz', 'https://osf.io/download/65c603153280d80ce0a3b235/', 1, 223337, '6271b538ceda1893a21f363dd7ad5efe52792d5d381bc94f85cf256a6c1ed487'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope2/output-summary/ASD-TD/cluster-summary_corrp1.txt', 'https://osf.io/download/65c603599b32ca0da697f5a8/', 1, 125, 'a17392317c41223124eb3ba22cc3e7957dd894f7d7894d66004952ae53454dc4'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope2/output-summary/ASD-TD/randomise-output_local-max.txt', 'https://osf.io/download/65c6035835be200d68a500ca/', 1, 27, '8a64a6a8a5f29b71c33f88f9c4440da4924dc71de6b67976a48736f0af8ba891'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope2/output-summary/ASD-TD/randomise_output_all.txt', 'https://osf.io/download/65c603599b32ca0db197f39a/', 1, 97, '5f6bf965ef7ef5b230b14612da044542d486d4eaf6cc2b305a15e6021b31e3f0'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope2/output-summary/TD-ASD/cluster-summary_corrp1.txt', 'https://osf.io/download/65c6035f3280d80cd9a3b1c6/', 1, 227, '3e6c45cf006604c8e92edf8e3960c1208cb5212a9e1ddb3bc5593b14908a99a7'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope2/output-summary/TD-ASD/randomise-output_local-max.txt', 'https://osf.io/download/65c603603280d80cd9a3b1c8/', 1, 123, 'e2aa1ee76edd1851e92975647bc63d6a14efb83a43abd55926a133e723ceba39'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope2/output-summary/TD-ASD/randomise_output_all.txt', 'https://osf.io/download/65c603629b32ca0db197f3a2/', 1, 202, '626f9177745f1f0eef72a093c2579bb6431e68ce77266a478f698ff0bdae30f5'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope2/output_clusterm_corrp_tstat1.nii.gz', 'https://osf.io/download/65c60349435c450cd8da78ca/', 1, 4857, '25dccc1f9760e0816730b8b93e2fa1a43a50c78749d8a799016d39bdd207bf9d'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope2/output_clusterm_corrp_tstat2.nii.gz', 'https://osf.io/download/65c6034a1a30ef0d68c34039/', 1, 3675, 'e25c01b1f60ebc742527871e5ddaf417c9f19ad396df2794dfbf3045995b1b42'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope2/output_tstat1.nii.gz', 'https://osf.io/download/65c603481a30ef0d64c340d5/', 1, 222179, '3170745041402a590e7835c5dab93eea83f69d31ad2891d8b11a283aaddcca37'),
    ('Data/fMRI/group-level-stat-maps/hyp/uptt/cope2/output_tstat2.nii.gz', 'https://osf.io/download/65c603483280d80cdaa3b43a/', 1, 222179, '6adec3184abc4362db43a2d3acdc6def5ee7652f45160b2790518f9916a26888'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-04_cope3.nii.gz', 'https://osf.io/download/65c5fd1e435c450cc9da76d8/', 1, 781506, '22672b460ce3346ef9b2e78422efbb63c521f42935dffcb592204846532f47a0'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-05_cope3.nii.gz', 'https://osf.io/download/65c5fd1f435c450cd0da7da0/', 1, 815319, 'a341f41800624640cfcd88dd2457fce3c18af2bb4a26a3af947d3044a0c714ed'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-06_cope3.nii.gz', 'https://osf.io/download/65c5fd1f35be200d61a506a8/', 1, 817814, '990e1c430916608f5947b06f22c002bdc6804d557f8c3b9b9c33bfbccafd12d2'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-08_cope3.nii.gz', 'https://osf.io/download/65c5fd203280d80cdfa3ab5a/', 1, 808960, '129eb98640f47e1dfb12c903687f82e54ab87833201ef7f7c0cf40854dd05739'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-09_cope3.nii.gz', 'https://osf.io/download/85ac4/', 1, 758093, '67a5d0fea05ad328c6bc1e26831cdb2b4465130b18b628a6467f9602e5aeb597'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-10_cope3.nii.gz', 'https://osf.io/download/65c5fd221a30ef0d5fc33d08/', 1, 825524, '47446b5bd901c1728a48e0b19544564850d5c0c8793d51de3c7c6cb96d19651c'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-11_cope3.nii.gz', 'https://osf.io/download/65c5fd241a30ef0d56c34748/', 1, 759585, '509104db79a4f463c2685bdeb141390ee8186a0c5018aad92d694a3ac09f5752'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-12_cope3.nii.gz', 'https://osf.io/download/65c5fd2335be200d61a506aa/', 1, 848759, '6182913f9d1ba4c7295a38b099481b34b44f8957bfbec84bbe9296599395bb66'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-13_cope3.nii.gz', 'https://osf.io/download/65c5fd249b32ca0dac97ee32/', 1, 844906, '33f884f2b85d500074663ba4154b9df50eb03377453ee51ce5ae5cd8ef9926fd'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-14_cope3.nii.gz', 'https://osf.io/download/65c5fd283280d80cdfa3ab64/', 1, 817651, 'a00e8ae0703b8bffcb20300391cb7b7b917596774ad7d689aca00829082af3c7'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-15_cope3.nii.gz', 'https://osf.io/download/65c5fd2535be200d69a4ff4e/', 1, 796031, '61432703c6a35692be9529a7fb2427c316dcb3be0e5ea282d1d2209834780e9d'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-16_cope3.nii.gz', 'https://osf.io/download/65c5fd283280d80cdfa3ab62/', 1, 849061, 'e68862a41a33f5902b3edd69b397cc9e96318c5ee597cbe9928dd2d968269b4d'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-17_cope3.nii.gz', 'https://osf.io/download/65c5fd293280d80ce0a3ac5a/', 1, 783528, '30d5e02901a0579e807484a286294cd311f83b455465b10b59e9a19143c5e260'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-18_cope3.nii.gz', 'https://osf.io/download/65c5fd29435c450ccada7871/', 1, 862129, '81ebd321cfdb3deb6841b2e098c83c6525d670729135e9d576f4b175d34679a6'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-19_cope3.nii.gz', 'https://osf.io/download/65c5fd2a3280d80cdfa3ab66/', 1, 830222, '8859a3affa936ade27ff09506bb5eaf0ac8a8e84847861c7d3b0f818935a2294'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-20_cope3.nii.gz', 'https://osf.io/download/65c5fd2c9b32ca0dad97eeb5/', 1, 865174, '1159539cbb0fd41897d1887dd09346d3613e9e525841222cbc24539775f84785'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-21_cope3.nii.gz', 'https://osf.io/download/65c5fd2d35be200d5ca50794/', 1, 868627, '8884d4bff0a0dcf28f1771c2757e0b31667cd8b6640faa46fdcb399ec75e48b4'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-22_cope3.nii.gz', 'https://osf.io/download/65c5fd2d1a30ef0d56c34750/', 1, 830776, 'c7379dfff45980b17ede69c9cf3bd6431dca5626d0bc7ce81b4ea2b31d2d4365'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-24_cope3.nii.gz', 'https://osf.io/download/65c5fd2e9b32ca0da797f5bb/', 1, 900254, 'b5e36bbd63c99548af211716dd66b40ef0d73540e7f0683177b6c32d0ce923a0'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-27_cope3.nii.gz', 'https://osf.io/download/65c5fd2f3280d80cdaa3b16c/', 1, 776434, '90f283235d6b2166cd480e1ca6fd9bc15a7a84dc254b790875e1fbcee260b1ef'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-30_cope3.nii.gz', 'https://osf.io/download/65c5fd329b32ca0dac97ee3f/', 1, 860334, 'f5a22f9c40213734f162194e2de28ffc9584fb1835ee3ddffbabafc6d91f0f32'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-31_cope3.nii.gz', 'https://osf.io/download/65c5fd313280d80ce0a3ac67/', 1, 805254, '011bde97dee7192ead3473cc86d3646c8b457be2c29a0c3ad5e6ce92a7a44502'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-32_cope3.nii.gz', 'https://osf.io/download/4w95j/', 1, 849547, '59410703c104873949bf95e8b6b0a33af0b89cda724ea8136a77a75c66a71676'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-33_cope3.nii.gz', 'https://osf.io/download/65c5fd311a30ef0d57c3496b/', 1, 807197, '07584a7e2f6f9f258ed456b3c15587e8457ae23d661a2b755763404a2d10d26c'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-34_cope3.nii.gz', 'https://osf.io/download/65c5fd331a30ef0d56c34757/', 1, 815865, 'c4f64e7acc50f48b3b7b7c4f5eef7dfee042a02b18a99088d0d9bea445072b3c'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-36_cope3.nii.gz', 'https://osf.io/download/65c5fd3535be200d5ca50796/', 1, 819931, 'b9d2c724c91a2fabc6d5a5a7d7b269d69bacf52a937c36b8882f2488bcc560c6'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-37_cope3.nii.gz', 'https://osf.io/download/65c5fd399b32ca0dac97ee43/', 1, 812934, '1d050b57f19cb937313c1ff9a028dc3ca90b8fa2691277408c8389e8cae64ea0'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-38_cope3.nii.gz', 'https://osf.io/download/65c5fd391a30ef0d57c34970/', 1, 798583, 'e0765941da8e6e48e00db0d9ee73b0373a787b701bf31de5d82631aea2a05f71'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-39_cope3.nii.gz', 'https://osf.io/download/65c5fd37435c450cc9da76dc/', 1, 820407, '0c3d543e70574e69bfdfdc475ff0695694a92ec8def0e397277d0549843b2a90'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-41_cope3.nii.gz', 'https://osf.io/download/65c5fd3a3280d80cd9a3af5a/', 1, 835822, '400f1683c0a22b26a6ab4d3c7c24936c65f7d3f82658e66fdd8178151c8c9c2a'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-42_cope3.nii.gz', 'https://osf.io/download/65c5fd3a1a30ef0d56c34759/', 1, 774956, '26be17582ee325a96781c7e0746af43304b22b86b499034f0a41439e17a3f8d9'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-43_cope3.nii.gz', 'https://osf.io/download/65c5fd3c35be200d69a4ff65/', 1, 745343, 'b9769744f9df1e4d5e0edde408335956a0556259e21317661f390e0641bd3cec'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-44_cope3.nii.gz', 'https://osf.io/download/65c5fd3d35be200d5ca5079a/', 1, 786427, '23975d5d62a67bc201f76d0864f5bc380ab51a7988dabe684e2ae2be2fa533fb'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-45_cope3.nii.gz', 'https://osf.io/download/8y59v/', 1, 894440, '07cb3a6660f14880cf11a17a25621f7e2cc6273d73d2548ac503e1bff6ab4669'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-46_cope3.nii.gz', 'https://osf.io/download/65c5fd0d35be200d69a4ff2a/', 1, 840992, 'bcc610da6bb3dbd93dc426eb24b0a5750db5513bc8df4ecc11180a33c63b53ba'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-47_cope3.nii.gz', 'https://osf.io/download/65c5fd0d9b32ca0dac97ee2a/', 1, 854171, 'bacfb7e3438c0bcc69a561faddf0b9f8e9fd24c4780bfeca92122a5846ce88e9'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-48_cope3.nii.gz', 'https://osf.io/download/65c5fd0d35be200d68a4ff19/', 1, 784167, '5a21a2315de4008bb2b4d7a0e7824a0c4d33f4310a6e0f525f6d7b86e99681e9'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-49_cope3.nii.gz', 'https://osf.io/download/65c5fd0d1a30ef0d5fc33cee/', 1, 781108, '630514eac0206abfb6b7a00dc6251214f47dcf9ff3be0c8826d942bd0e079266'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-50_cope3.nii.gz', 'https://osf.io/download/65c5fd0d435c450cd0da7d8a/', 1, 833870, '4c4f9c63b6fb448cd5166c4a9ec2c1cd462aaa4a48685d743c1650f27a851de3'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-51_cope3.nii.gz', 'https://osf.io/download/65c5fd12435c450cd0da7d94/', 1, 831259, '0ed8d99bad88d8fc6f21c23d2fed8ee948df05014d0e804ead1736adc04e014d'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-52_cope3.nii.gz', 'https://osf.io/download/65c5fd10435c450ccfda7a91/', 1, 838338, 'fa76b8f64e5afbeb394c6acbb79608c57903f0ebc01c6833c44d8c8fe0eec7b4'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-53_cope3.nii.gz', 'https://osf.io/download/65c5fd121a30ef0d56c3473e/', 1, 840791, 'e1a8f7af3b63d4c29516117e91f724854eac53354ca6e18daebf5a1ccbc53df6'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-54_cope3.nii.gz', 'https://osf.io/download/65c5fd139b32ca0da797f5b6/', 1, 866897, '03a28ba4b36111ffe0b6d94aafcfa0871121b565b33341f17ee42a885a19ba76'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-55_cope3.nii.gz', 'https://osf.io/download/jp8e9/', 1, 814169, '7db819780534934cbae727e5e3e45b554041a3eb8f559de74cfac484d6ff7046'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-56_cope3.nii.gz', 'https://osf.io/download/65c5fd163280d80cdaa3b15a/', 1, 783372, '14ee448bf948d7b2cc27f22e175ad1b99eca00cbc9d5d121a1b5802a1cc434e7'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-57_cope3.nii.gz', 'https://osf.io/download/65c5fd17435c450cd0da7d9a/', 1, 856028, '754db32f3e505714458331289a10774ea4bd878ad3a1eede47c0c9a2aa91b9aa'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-58_cope3.nii.gz', 'https://osf.io/download/65c5fd1635be200d61a506a2/', 1, 856906, 'a0a873f0b21d4e76d154749c12c2a5b7a53e35ba14d2e7d130eb38c312b5238e'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-59_cope3.nii.gz', 'https://osf.io/download/65c5fd181a30ef0d5fc33d03/', 1, 812143, '4b3f53caf368646a9d81a3747f7368f6ac94636339b12df8ec1667956ac99927'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-60_cope3.nii.gz', 'https://osf.io/download/n6crw/', 1, 819229, 'babd7306047d4f256d210d76c40b35d5c043a4e6ccbc7db92ca344189e992bdb'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-61_cope3.nii.gz', 'https://osf.io/download/65c5fd1b35be200d5ca50790/', 1, 842889, '224feb8b1a16f86c05e3ac1e4f81e31d0360c90b2997fd84970d3e3d392e67a5'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope3/sub-62_cope3.nii.gz', 'https://osf.io/download/65c5fd1b35be200d61a506a6/', 1, 860168, '051364059af2279a3ad77e1f6bd92451b7323e8881c06f96af612acc94183bea'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-04_cope4.nii.gz', 'https://osf.io/download/65c5fda1435c450cd0da7e3a/', 1, 781520, 'eb48cef1f283ec8a6fb40a44b5457ed924d88b3fcd4ed74226e9b05b3f2c4f69'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-05_cope4.nii.gz', 'https://osf.io/download/65c5fda01a30ef0d5fc33d90/', 1, 815325, 'a2d38f7aea6da12f935a294cade3dad0daec3ce2d28d2eaafce6a6f26add0242'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-06_cope4.nii.gz', 'https://osf.io/download/65c5fda03280d80cd9a3af8b/', 1, 817834, 'a11b72b08167f330acaca60e66d11885b1882679b09bb1400ae5c321200924ac'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-08_cope4.nii.gz', 'https://osf.io/download/65c5fda3435c450cc9da770f/', 1, 808974, 'f5113c14de809e2fe9b8dd847f9e1f54cb391b8728bae21e2a5179d7f35888c9'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-09_cope4.nii.gz', 'https://osf.io/download/98mhu/', 1, 758032, 'e567d9e708d49508fc1c9a11bc8da1a51a300a056b769369b19bcaa59ff24686'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-10_cope4.nii.gz', 'https://osf.io/download/65c5fd743280d80cd9a3af76/', 1, 825538, '660f890c61790aaffb265df7cdda2b4dd01ddcafb47ebe3772e481373cee431b'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-11_cope4.nii.gz', 'https://osf.io/download/65c5fd763280d80cdfa3ab99/', 1, 759592, '8ca037135bf6f3020bbbdf84cd50e4331f0da4d7dd61a11b78c1d01e08986ace'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-12_cope4.nii.gz', 'https://osf.io/download/65c5fd77435c450cd0da7e09/', 1, 848747, 'a0208aa7326f7c828d2868edc9fb3361e9f8f63a47cf7287ad5555e15ae74e04'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-13_cope4.nii.gz', 'https://osf.io/download/65c5fd773280d80cd4a3b007/', 1, 844960, '2f464a1697e85d35308108250301cd8cae59cfb471aa59cb5cb6363ec696a7d3'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-14_cope4.nii.gz', 'https://osf.io/download/65c5fd781a30ef0d5fc33d70/', 1, 817661, 'e0ab2ef8322496e4b9a26893765e10946aaa362af19eb7495f79f0371c9e15e2'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-15_cope4.nii.gz', 'https://osf.io/download/65c5fd783280d80ce0a3acbe/', 1, 796025, '799c56edf250c2401ccf8af7246a7fc29c6f2ee5094bcc607cff71062d5f561a'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-16_cope4.nii.gz', 'https://osf.io/download/65c5fd7b1a30ef0d57c349a7/', 1, 849089, '7afeeab2f967853e7d6cbb320cc627e933b2a5a0802eaef42b5ad391a143ae0e'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-17_cope4.nii.gz', 'https://osf.io/download/65c5fd7c435c450ccfda7b0a/', 1, 783526, '5a314148ebf7b266e6da87c73e2e0d22fcc5457379674f4bdd40c4e56f95935b'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-18_cope4.nii.gz', 'https://osf.io/download/65c5fd7b435c450ccada78a9/', 1, 862127, 'e078aa72576a3584cd59ecfc6eb08e61323c0210ffdb3abad7fa8155f80136cb'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-19_cope4.nii.gz', 'https://osf.io/download/65c5fd7c1a30ef0d56c34776/', 1, 830213, '38f03637ff30877fa5455d76cc1ae0c87e6852b26b03466bdd4c0b2acb9185c0'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-20_cope4.nii.gz', 'https://osf.io/download/gd8z4/', 1, 865167, '2233f2df8ab0a180ed9fa10c980b6064d811b4cdc7e6ecf063073c3f48be465a'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-21_cope4.nii.gz', 'https://osf.io/download/65c5fd7e1a30ef0d56c34778/', 1, 868625, '8df1e4f8688864f40ad28eda092f8fb4d1bdd6c1f32c4d5772e42faa10c79750'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-22_cope4.nii.gz', 'https://osf.io/download/65c5fd829b32ca0da697f3f6/', 1, 830794, 'f483f6a89b9a7ff272f5cdc9d06e675afbec0acb5675a883e5d53b372cc8c89c'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-24_cope4.nii.gz', 'https://osf.io/download/65c5fd821a30ef0d56c34784/', 1, 900277, 'ae817ebc744cabfe51a4211f512f29e068e47ae0315afc55d2b7d5574ad5aa4a'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-27_cope4.nii.gz', 'https://osf.io/download/65c5fd81435c450cc9da76fc/', 1, 776430, '595d7e84f34fe72c2d951b8f6a281aef423920ff986c9c76faab188c673f6761'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-30_cope4.nii.gz', 'https://osf.io/download/65c5fd8235be200d69a4ffc8/', 1, 860349, 'f9ae502529328ee7c89d75d7e444044184ad516fe6c40e2036d58ba0dfa04c0b'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-31_cope4.nii.gz', 'https://osf.io/download/b5kq4/', 1, 805283, '0a339cfd4b0fdc3d3f9fbffbe075c0802a00fb33e96d6ebd66d4bc69b4108780'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-32_cope4.nii.gz', 'https://osf.io/download/65c5fd849b32ca0da197f4c9/', 1, 849545, '6830b459bc9b48a68a74820ce9801b3b2ad3d55cefd610e737b7217814e2976f'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-33_cope4.nii.gz', 'https://osf.io/download/65c5fd88435c450cd0da7e25/', 1, 807201, 'ce717a0dd523863d6250794568a39eada0c59394ee2271810259e2d730223b6f'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-34_cope4.nii.gz', 'https://osf.io/download/ahcr2/', 1, 815819, '3f651c757332ed22fcdae48c07dab2256b530329e11f51197c1049e9c2571973'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-36_cope4.nii.gz', 'https://osf.io/download/65c5fd8735be200d69a4ffcb/', 1, 819928, '04bc21c9db9158b60184e366cae37d74b851bd6641b4c002c2a08a60b5b22e7b'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-37_cope4.nii.gz', 'https://osf.io/download/65c5fd8a35be200d69a4ffcd/', 1, 812938, 'dd7428a8f1fbab0e2652423f588ed902cb773b0182edc281f145597cde5fc26a'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-38_cope4.nii.gz', 'https://osf.io/download/65c5fd88435c450cc9da7702/', 1, 798588, 'f4455aa3ab619feec2705a8ff0eb9ea5f9b7bc073ccda0c1d3a5bd37dc12b29f'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-39_cope4.nii.gz', 'https://osf.io/download/65c5fd8b35be200d5ba5035e/', 1, 820451, 'de34b2059f524aaab588f0f99c3fc4f8fa23df07a3251bfb7cbd1b7f88e9c6b1'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-41_cope4.nii.gz', 'https://osf.io/download/65c5fd8c9b32ca0da697f3fe/', 1, 835836, '2c7f5291097752fe74f3d4f33a3224bb7863cd2a59f7a849bf1c14471c20d3ea'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-42_cope4.nii.gz', 'https://osf.io/download/65c5fd8d3280d80cdaa3b1b1/', 1, 774941, '0a4f8e7faa6a5f88191cba46ff5dde907d30428d765beda89469c8ae9a73aa8f'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-43_cope4.nii.gz', 'https://osf.io/download/65c5fd8d1a30ef0d57c349b8/', 1, 745343, '83ac017cb5e892b9c6072195d00028ab385fdae57a33bbb094ace41e6526c5d8'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-44_cope4.nii.gz', 'https://osf.io/download/65c5fd8f3280d80cdaa3b1b3/', 1, 786434, 'c51f1daae419d4a6928fdf82e81daf148d0b0e5e8d3d5014b54bb99683c9da70'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-45_cope4.nii.gz', 'https://osf.io/download/65c5fd8f435c450cd0da7e2a/', 1, 894422, 'eda67d132ccf1c738b5da85e58856121e8230713f28678e6bcbf60a6688070a5'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-46_cope4.nii.gz', 'https://osf.io/download/65c5fd9035be200d62a506ff/', 1, 840990, '6a5b3fbb8bf05d05d65331690c220211bdab3fd0a26329fff7a01260a06936fe'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-47_cope4.nii.gz', 'https://osf.io/download/65c5fd92435c450ccada78b9/', 1, 854155, '297b8950d839b403034b549cbe1226bc2fdcfa864cc4ff545de03d03ab347bd0'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-48_cope4.nii.gz', 'https://osf.io/download/65c5fd923280d80cd9a3af83/', 1, 784160, '87164e09befc9f1d90c066f9040ce20fb57908bd8b110e595cd09f4e3a89e7a7'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-49_cope4.nii.gz', 'https://osf.io/download/7fbjy/', 1, 781117, '00cdf760121ec2a6193677ffe7a66ac84b7d104ff35d126d340a49a836eccb58'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-50_cope4.nii.gz', 'https://osf.io/download/65c5fd959b32ca0da197f4ce/', 1, 833848, '17068e555ebd9ed929a0c09d7dd9beb5be899f5b794eb58d08ef2bb4b6a24bf6'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-51_cope4.nii.gz', 'https://osf.io/download/65c5fd971a30ef0d57c349c1/', 1, 831234, '54fbde2e4a9f8b2ab29aec7d77adc8f1ace39ab13e561a1fe6d90663873fc810'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-52_cope4.nii.gz', 'https://osf.io/download/65c5fd973280d80cd4a3b00b/', 1, 838312, '62ea87981e343b09bcb68e30bca63b983fa58965bb9ef5093bae1b248c382795'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-53_cope4.nii.gz', 'https://osf.io/download/65c5fd963280d80ce0a3ace9/', 1, 840824, '4cb53c3051c69bc29831cb3a001f1c425d235aff1a40ebf803fac39948825430'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-54_cope4.nii.gz', 'https://osf.io/download/65c5fd9835be200d6ea4fe79/', 1, 866929, '60337696220d3f38ec7f9d7e0df7746ec42e925d4822c2f38f5358b8af92a58f'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-55_cope4.nii.gz', 'https://osf.io/download/65c5fd981a30ef0d56c3479b/', 1, 814147, '6745b2e7a0b2e608eb0346f5a7ea309ffc718327936330a272611c3e82e7fc63'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-56_cope4.nii.gz', 'https://osf.io/download/65c5fd991a30ef0d5fc33d80/', 1, 783388, 'ba7768e3e2d9365efcf52de3411efea549ef6540cb4ceadcb498a105007d9ff5'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-57_cope4.nii.gz', 'https://osf.io/download/65c5fd9b435c450cc9da7708/', 1, 856024, '4ef20270ab455149cc841b705b8583f534d55b8174357852e9b180cf69722339'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-58_cope4.nii.gz', 'https://osf.io/download/65c5fd9c435c450cd0da7e34/', 1, 856904, 'e9d36d8888be3b09f991818ff9bcc5c2885435bcef56a0bc2f90859c1b6a48f6'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-59_cope4.nii.gz', 'https://osf.io/download/65c5fd9d1a30ef0d4dc34aca/', 1, 812137, 'e53172598eb6d9d455a024833a793406ef7fe56f3a105acdb6103f4fdca01da8'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-60_cope4.nii.gz', 'https://osf.io/download/65c5fd9c35be200d6ea4fe7d/', 1, 819239, 'a0c61b6d2b02dba3ab5195ae4c181c09c79fbf4289f6759e1af43fbdc18069cb'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-61_cope4.nii.gz', 'https://osf.io/download/65c5fd9f435c450cd0da7e38/', 1, 842908, 'c6f7325cee435087bc18236ec8c472c284d77ac4e4eb05556450eee7c28bbedb'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-62_cope4.nii.gz', 'https://osf.io/download/65c5fda2435c450cc9da770d/', 1, 860178, '860a09a5e7e5b6f8455f85e049c459b2e3a0158e90d6eb4538bdbe8a8d738a62'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-04_func-mask.nii.gz', 'https://osf.io/download/v3br4/', 1, 17602, '4ae2c19f50ad16f78c19555c711d97f5e594576269c8bceb13f8a6a1eb40d06c'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-05_func-mask.nii.gz', 'https://osf.io/download/65c5fd709b32ca0da797f5eb/', 1, 18679, 'c2bf23a5c26ca485a3fc05717ddab927c66ec19362ab86e8fd7a7577c9839d6f'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-06_func-mask.nii.gz', 'https://osf.io/download/65c5fd703280d80cdfa3ab95/', 1, 19317, '8a2de3b5471752fec5c04fe732e7c6f961610e84106231ae44f072e99eb98c8b'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-08_func-mask.nii.gz', 'https://osf.io/download/65c5fd6f1a30ef0d56c34770/', 1, 18202, '3074b5690494fab7cc08394a177e35834569773b05b20222bfdb55200f5542ac'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-09_func-mask.nii.gz', 'https://osf.io/download/65c5fd7135be200d5ba50355/', 1, 17352, 'e0bc82b3ce8c8c14ca5603817892f07878564fc93b4fb1294530ddebcf9800ff'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-10_func-mask.nii.gz', 'https://osf.io/download/65c5fd7235be200d69a4ff9d/', 1, 18448, '7dd55de1d10cea10fe8c9cf28bec88fa80ae20fc670e681c80118646516023b7'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-11_func-mask.nii.gz', 'https://osf.io/download/3gukp/', 1, 17556, 'bc462c26cb53124ca77659c2a80b832bc6bcef43a640311c35be08e18383641b'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-12_func-mask.nii.gz', 'https://osf.io/download/65c5fd3d9b32ca0da697f3cc/', 1, 19278, '740c37c8c7a3df743d91f006e3ec66f75e4e9a36d2c63e4e4e6236caad99880a'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-13_func-mask.nii.gz', 'https://osf.io/download/vb475/', 1, 18474, '4e50ba569ec58cc41bb35fa14ca8bc414ed5ac2c7125282891f80c9ebbbdca1c'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-14_func-mask.nii.gz', 'https://osf.io/download/65c5fd3f1a30ef0d56c3475f/', 1, 18717, '21542a4cb0b5739c1f6e42819442ae24666b346998b5659afbad39a09f1dcd7d'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-15_func-mask.nii.gz', 'https://osf.io/download/65c5fd4335be200d62a506af/', 1, 18130, 'b5f6babc84f9483b6e6b6330ff171d6ccff7e5d4b2bbd3edb7e6e64a6f1df0e9'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-16_func-mask.nii.gz', 'https://osf.io/download/65c5fd42435c450ccfda7abb/', 1, 18653, '1b62f4f861c6dc1c74a89c0447f1a47da6ace9dd8553de6a894907233180dc8a'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-17_func-mask.nii.gz', 'https://osf.io/download/65c5fd443280d80cdaa3b196/', 1, 17680, '53208b4c42b1cbad2073e90771586501a671588a6f29fb0790e16367332f4b29'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-18_func-mask.nii.gz', 'https://osf.io/download/pg8yt/', 1, 18745, '402045549730891034b046af05426bf937ba0584a65c9a239a7d07ed2a842232'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-19_func-mask.nii.gz', 'https://osf.io/download/65c5fd431a30ef0d57c3497b/', 1, 18413, '9e381f279999d439164b8bfee36fdf9a38b4a551fc8030869f1cc77a213a0ff0'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-20_func-mask.nii.gz', 'https://osf.io/download/65c5fd481a30ef0d5fc33d34/', 1, 18768, 'dfd8d4565cae233886ba8cfc392ea11ed78c5fe51e0da241dad9df33d7254be0'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-21_func-mask.nii.gz', 'https://osf.io/download/65c5fd4735be200d69a4ff79/', 1, 19097, 'd7f16976d8f962a30877d638a679d6309d6e847c436b15d026f3ee1639c83cd2'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-22_func-mask.nii.gz', 'https://osf.io/download/65c5fd4c435c450ccfda7acd/', 1, 17930, '221fc2d284be3e4a51a8c4ec868da6d901ed9bb57713d87cb483a89828deecb1'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-24_func-mask.nii.gz', 'https://osf.io/download/65c5fd481a30ef0d5fc33d36/', 1, 19327, 'fd65dc7d2ea0ef25cd42fa82dbfab35ffe5b0353970fbd8bb39bd3f0a43d55a8'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-27_func-mask.nii.gz', 'https://osf.io/download/65c5fd4b1a30ef0d5fc33d41/', 1, 17871, '57cdd3f33e3bd2038aaab229222e68ab5ee5bbf21b9a78d81afa545b23f72e3d'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-30_func-mask.nii.gz', 'https://osf.io/download/65c5fd4b9b32ca0dac97ee60/', 1, 19009, '02d6e46271177fc9f337fb4ee9325a2dcedceeb73cc2a60a3868f26484c600d6'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-31_func-mask.nii.gz', 'https://osf.io/download/65c5fd4d9b32ca0da797f5d1/', 1, 17951, '5eb74eedcf6aa868787bccbb6f8801b73d01cd72b2fe242e8455d4bcead261a8'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-32_func-mask.nii.gz', 'https://osf.io/download/65c5fd4e35be200d69a4ff7e/', 1, 18225, '0c1f0299583cca4aca2ad8a5ee9017c127f788003580b16a22877c145b700743'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-33_func-mask.nii.gz', 'https://osf.io/download/65c5fd509b32ca0dac97ee64/', 1, 17925, '6069e411af55b7722f307f4104dfd342619ceaf79e663d7d024e4d43e126498f'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-34_func-mask.nii.gz', 'https://osf.io/download/65c5fd5235be200d69a4ff82/', 1, 18587, '71661b73ec6cfa7a891964280f43ccda09012b98e6d1a80634837e345eb7e825'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-36_func-mask.nii.gz', 'https://osf.io/download/65c5fd529b32ca0dac97ee66/', 1, 18323, '1b530e181f6f2db78ec33bf0783388a01577b04657024b464c8cd729686e711d'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-37_func-mask.nii.gz', 'https://osf.io/download/65c5fd539b32ca0dac97ee6a/', 1, 17789, '0bd5ffdbeadca0b3fc4e3bf1cc93c8a6b14c3eb81f4b9677c0fdcefee8b173d4'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-38_func-mask.nii.gz', 'https://osf.io/download/65c5fd529b32ca0da797f5d4/', 1, 18446, '7ddff63fe0d2a2d913b49d3a102eed8f3cc3a5a84454519f186d86c67a0bd5ff'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-39_func-mask.nii.gz', 'https://osf.io/download/65c5fd543280d80cd9a3af67/', 1, 18378, 'f5890d9fb28b9d13b9623cc2e7d1cbc67a980c97e6fd68a3246582e79b3b5d7e'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-41_func-mask.nii.gz', 'https://osf.io/download/65c5fd553280d80cdfa3ab82/', 1, 18192, '2e57a87c8ff70f419845989b39ddef7e8cc7d06666c7d377b0e10aa2a68b74e7'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-42_func-mask.nii.gz', 'https://osf.io/download/65c5fd579b32ca0dac97ee6c/', 1, 17973, 'e1e8396f5d0b0f258aaa8b133fea770b7c45ae592969dcf45317c65369702356'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-43_func-mask.nii.gz', 'https://osf.io/download/65c5fd579b32ca0dac97ee6e/', 1, 17876, '9ad78bc1f5d9d463c7eaa710a99f7ae2e1b17ca5901aed19f3f187bee717fc0a'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-44_func-mask.nii.gz', 'https://osf.io/download/65c5fd58435c450ccada7899/', 1, 18212, 'b7fd96b2dc6d96fff41910e54f55dfee1a296148fcd63844f2664aabcb2d0b16'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-45_func-mask.nii.gz', 'https://osf.io/download/65c5fd5a9b32ca0dac97ee70/', 1, 19132, 'c69e5983458c09b562b8f5ac261331fa3055959cbf94a153788e1c3f540da5cc'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-46_func-mask.nii.gz', 'https://osf.io/download/65c5fd5b35be200d69a4ff8e/', 1, 18648, '283e90d4965dfca10d4033ebfdad7dbeb06842ecbb55d195a2d334572c685469'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-47_func-mask.nii.gz', 'https://osf.io/download/65c5fd5d435c450ccfda7ad7/', 1, 18433, '2549a3a438dff4833c721ec57d936a535270f6f5f13278b513552eb9389fc4f5'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-48_func-mask.nii.gz', 'https://osf.io/download/65c5fd5e435c450ccada789d/', 1, 18103, '21cf74eaea46d65e51b6598cedb526f28c5fc33a488a06001939a11be98717a6'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-49_func-mask.nii.gz', 'https://osf.io/download/65c5fd5d9b32ca0da697f3e3/', 1, 18401, 'ffec76ab0e3b1532e303101d63d3d1cc4d1d78af60b623613d1b45fb0b3e3203'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-50_func-mask.nii.gz', 'https://osf.io/download/65c5fd6035be200d62a506e4/', 1, 18749, 'e1873a8535d96aacf9ff52ffbc4ab17c6e70b86129ec8e6eccfe89670c6e0f89'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-51_func-mask.nii.gz', 'https://osf.io/download/65c5fd6035be200d69a4ff93/', 1, 18677, '18e60b0962898dc800d34f37f77582aadb4c1d05615546bc9ef1d417edd10db4'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-52_func-mask.nii.gz', 'https://osf.io/download/65c5fd629b32ca0da197f4bb/', 1, 18592, 'e56f8b0a993ddc93e8da282dfcd7a45dde9d9fcb80274386f71fbf6d25d6b5aa'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-53_func-mask.nii.gz', 'https://osf.io/download/65c5fd649b32ca0da797f5df/', 1, 18819, 'b42af94d69b70fe3b2f36702b13a89d14021691241e33ff6388a804a2d9b03c8'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-54_func-mask.nii.gz', 'https://osf.io/download/65c5fd619b32ca0da797f5dd/', 1, 19784, '31544b1a80aff8d4cc8805f6f2e9d9dd96b5b3f17744d7112ddcdb6e83a12775'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-55_func-mask.nii.gz', 'https://osf.io/download/65c5fd653280d80ce0a3acaf/', 1, 18368, '0f2700025dc53dbfe19ddc8767d7d9fedb104bc02dfce5181182167219a7abc8'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-56_func-mask.nii.gz', 'https://osf.io/download/65c5fd66435c450ccfda7adf/', 1, 17564, 'a9a54d6a593d2838bffdac5eb4039535b8c116f701b41cf201d8564988e921a7'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-57_func-mask.nii.gz', 'https://osf.io/download/65c5fd661a30ef0d57c3499b/', 1, 18816, '8c25d2b733f0566e7a1bc4cdde2c8773c2f6f1c22fdd093872e48cc79b9e11fa'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-58_func-mask.nii.gz', 'https://osf.io/download/65c5fd6735be200d5ba50352/', 1, 19125, '266ac4744dd099c7da4742364dcb7c3e178704e1f6f968c900c4f5256eaa8261'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-59_func-mask.nii.gz', 'https://osf.io/download/65c5fd6b435c450ccfda7af4/', 1, 18988, 'cc7c324c2bf8cb5e4a342298635af37f4604139dea660e7022389976303b4173'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-60_func-mask.nii.gz', 'https://osf.io/download/65c5fd681a30ef0d57c3499d/', 1, 18651, 'b6c3d3c77703ea77ea7b02486ce44cd3f0e7880ebd3a266cfa1c5729917af7a6'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-61_func-mask.nii.gz', 'https://osf.io/download/65c5fd6b9b32ca0da197f4bf/', 1, 18504, 'b45f2334fc1c160f16b34b455ac37db2a976e71304b450d097b664f3f304bb40'),
    ('Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-62_func-mask.nii.gz', 'https://osf.io/download/65c5fd6b3280d80cdaa3b1a9/', 1, 18783, '2cbc721dbba0098a248bd1e79b6ab62b45652ba0144e7fee316f1f95e9dc5d69'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-04_cope1.nii.gz', 'https://osf.io/download/65c5fdb4435c450cd0da7e4c/', 1, 780506, 'cc6558e9564ded5abd277e5d445c25b8f9334b2a6b8f6e2ea040ab6618c34230'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-05_cope1.nii.gz', 'https://osf.io/download/a6qch/', 1, 815087, '61c9e67050c32b9b536a7d14534c1cdc894d441e3c463e4c65879f5e85548bf8'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-06_cope1.nii.gz', 'https://osf.io/download/65c5fdb51a30ef0d5fc33d9b/', 1, 816665, '258ec88e4e11112a76184edf99b612228860552767c928d8ab0ff44b6230dfcc'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-08_cope1.nii.gz', 'https://osf.io/download/65c5fdba35be200d6ea4fea4/', 1, 804521, 'c79e40df465930f724d6acff969d96e2e2579548262e0902dbb2446b8d71b81a'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-09_cope1.nii.gz', 'https://osf.io/download/65c5fdba9b32ca0dac97eec0/', 1, 752237, 'e8c4fde175b0ebdad22bed999381dc82ce607460473a2f35d9da5ba4b40abea5'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-10_cope1.nii.gz', 'https://osf.io/download/65c5fdb89b32ca0dac97eebe/', 1, 825339, 'a0ac25c7f4063367070e8213c272272c05934e0e7598d905096a2016338929d2'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-11_cope1.nii.gz', 'https://osf.io/download/65c5fdb81a30ef0d5fc33d9d/', 1, 758123, '40cab4ff1f3b8b92df20a6482cee5cb99e63d4df218c7b17b27d31f8cbad7a1a'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-12_cope1.nii.gz', 'https://osf.io/download/65c5fdbc1a30ef0d56c348b8/', 1, 843698, '01f30b710912f513f4e405d6923a1e38e1fbebc83fe6e4db428222531c437016'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-13_cope1.nii.gz', 'https://osf.io/download/65c5fdbc9b32ca0db197edb1/', 1, 840625, '249241c5eb4e51bd7788a17d605876c336cf73109989711e8e6753b9ea0c6b05'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-14_cope1.nii.gz', 'https://osf.io/download/65c5fdbd9b32ca0dac97eec2/', 1, 816917, '30f4a30fc445612071623505928c90a038e4373610a893f3c490cd7b8da37ec4'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-15_cope1.nii.gz', 'https://osf.io/download/65c5fdbe35be200d6fa4ffa5/', 1, 796245, '7d7b183f15b9e46723890d0c5a339b449ccdc465cb126dd2a6f235e83430def0'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-16_cope1.nii.gz', 'https://osf.io/download/65c5fdc11a30ef0d57c349d9/', 1, 851939, 'cfaff28439c52d34aeeff688a3afc6120b9914aeab0c615eedec8ee1e25d6349'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-17_cope1.nii.gz', 'https://osf.io/download/65c5fdc11a30ef0d5fc33dca/', 1, 785683, '07df4f0009695094094a6c251d534830c63cf84cdcb363df141499f1363bb2fc'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-18_cope1.nii.gz', 'https://osf.io/download/65c5fdc13280d80cd9a3af91/', 1, 861033, '8d3a00685a26ce317847e837f8dc11165a252f091c8e95dabaa3cc16cf1f9070'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-19_cope1.nii.gz', 'https://osf.io/download/65c5fdc235be200d6ea4feaf/', 1, 837404, '8b2bd900024fb1179e1d9dfdf764a196a212c62dedff4caf036186b7139e29a6'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-20_cope1.nii.gz', 'https://osf.io/download/65c5fdc2435c450ccfda7b3b/', 1, 868073, '28830376044a424e0e18098f7c8cadf0816fc1edbb5a6744e923aaca94f3cd49'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-21_cope1.nii.gz', 'https://osf.io/download/65c5fdc635be200d68a4ff3e/', 1, 863081, '2dacc6fbe352777e53b174616e2d9516072bd4f189bbcd702bc0291994e62541'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-22_cope1.nii.gz', 'https://osf.io/download/65c5fdc63280d80cdaa3b1cc/', 1, 830770, '81347085c6905383fc26cb9473a83c7027c44e81b5232d85127aef379f13d66a'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-24_cope1.nii.gz', 'https://osf.io/download/65c5fdc7435c450ccada78cd/', 1, 900807, '379d85ff0fbbd2fc9899b8d219881ffbed39495dda65043ed57c294feb63e8fb'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-27_cope1.nii.gz', 'https://osf.io/download/65c5fdc83280d80ce0a3ad18/', 1, 776295, '0d2e8d6e0b2582a01d357000513e1463bb8a2ff1a52cd6f6138c1f2a63cb675d'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-30_cope1.nii.gz', 'https://osf.io/download/65c5fdc81a30ef0d57c349e0/', 1, 856606, '2a9a9e18439cfc247878ed7b588f1595ec2796a49b84371879dcde2d1083309e'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-31_cope1.nii.gz', 'https://osf.io/download/65c5fdce435c450cd0da7e72/', 1, 806876, '78bc874784e8b396b8ad9049b8d88084b213405bb2609d67a3dbe5c22418948c'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-32_cope1.nii.gz', 'https://osf.io/download/65c5fdcc9b32ca0da697f41b/', 1, 840437, '600711ef7dfd2ac283641f45a48f5a5e2f25975a6961fbc9ea5a99ffbfcb464e'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-33_cope1.nii.gz', 'https://osf.io/download/65c5fdcc35be200d6ea4feb6/', 1, 801703, 'af8856fcf06fe2a5c5193ccaf941de6d95f51535fd4ee1d5e9782ef971664b5e'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-34_cope1.nii.gz', 'https://osf.io/download/65c5fdce1a30ef0d57c349e2/', 1, 824628, '7c0f99a3bba21eaf55bb4c73aaac81a6487dd4bf013680ffa6b0b4e8dca82e5d'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-36_cope1.nii.gz', 'https://osf.io/download/65c5fdce9b32ca0da197f4df/', 1, 819587, 'a03e1633235d9d25a6a071721ee47880689a53d9bc600bd92f00eb2b953a6be2'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-37_cope1.nii.gz', 'https://osf.io/download/65c5fdcf35be200d6ea4feba/', 1, 813510, 'af31cc5a43a655e21761cf776990ff1434b557da3168146274619cd267e4b040'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-38_cope1.nii.gz', 'https://osf.io/download/65c5fdd29b32ca0da797f741/', 1, 801181, '214b9f46f3a1a4d1cc26a5a04aa2c86ccc83ab7ea8542bb403d0ae98ffde6e4a'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-39_cope1.nii.gz', 'https://osf.io/download/65c5fdd31a30ef0d57c349ea/', 1, 819635, 'e0647f73a4b3f48d0c03b397251551a23f529653480355a20246312043fabaa1'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-41_cope1.nii.gz', 'https://osf.io/download/zp2bs/', 1, 836623, '40433367ee837619126008fd8a729d0a93a3f60b6191a66e4553a52ef0700756'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-42_cope1.nii.gz', 'https://osf.io/download/65c5fdd41a30ef0d5fc33dcf/', 1, 775946, '424c6798fc3f70905c933524ffb161d250ca7c7f8cbdd454657b1b259d19dd2e'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-43_cope1.nii.gz', 'https://osf.io/download/65c5fdd63280d80cd4a3b020/', 1, 744018, 'a00c8fea58b65153cc9276edde8aafb457f06f862ee29ed490e0ffe5677f5bd7'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-44_cope1.nii.gz', 'https://osf.io/download/65c5fdd73280d80cd4a3b022/', 1, 792576, '5646145090912e49b41d3ae8bbfc62280048043f693cbacb261845d22adff219'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-45_cope1.nii.gz', 'https://osf.io/download/65c5fdd835be200d6ea4fec5/', 1, 893672, '0bec52b10bc14bf7da003d71f7ba592037182e0eb7e0773b000bf51b14057bbc'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-46_cope1.nii.gz', 'https://osf.io/download/65c5fdd89b32ca0db197edd4/', 1, 850933, '1b618b5091226aa3289982dba82ddec6ef4f1b37e4efa547268775f95690c08f'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-47_cope1.nii.gz', 'https://osf.io/download/65c5fdd89b32ca0dac97eef3/', 1, 848361, '2145b0cfb07c9ff8516031474534e6b3274c869a5bcc225a89189adc04a299f3'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-48_cope1.nii.gz', 'https://osf.io/download/65c5fda69b32ca0da197f4d0/', 1, 783086, '31579adbdd3553daefedd1ee350e14074cb7239727586fc94bce4b4f0a032901'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-49_cope1.nii.gz', 'https://osf.io/download/65c5fda61a30ef0d4dc34acd/', 1, 780259, 'b653b34ccf5b9d0c704046c4e43c49e1f850ddc2d9716fbf99014783af6172da'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-50_cope1.nii.gz', 'https://osf.io/download/65c5fda93280d80ce0a3acf2/', 1, 832837, 'ceda84d94dbb9499db7f961dd40d93cd0866a01f65fcb27e0273f86c14aaaeb1'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-51_cope1.nii.gz', 'https://osf.io/download/65c5fda91a30ef0d57c349ce/', 1, 826932, 'a93a1e5624e7f216c381553725fe915e41bb8c17458b3e0729d8f99985e83f4e'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-52_cope1.nii.gz', 'https://osf.io/download/h9x7e/', 1, 845895, 'ae05ef75c763cae2e9b0e15dedf73bb396b3034b81a086368c382899b20ca6dc'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-53_cope1.nii.gz', 'https://osf.io/download/65c5fdab35be200d6fa4ff8a/', 1, 840110, '17d56e074fdca8c0fd8102b7ce7375706a095dfdde357dc8d88b96cb4fe808bc'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-54_cope1.nii.gz', 'https://osf.io/download/65c5fdab9b32ca0da697f412/', 1, 871672, '726dacdd3684174443b1239650ccadd0f842a1c1cac45066a03b81c5b203cbf9'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-55_cope1.nii.gz', 'https://osf.io/download/65c5fdae35be200d6fa4ff8c/', 1, 815346, '8bf7b67c30a91b2613db76c3534a681b6653b3e73609664e53ee92e1e5d7a94a'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-56_cope1.nii.gz', 'https://osf.io/download/65c5fdae35be200d69a4ffef/', 1, 791150, '2eed2588ff69af0f624b9b77b20654350365a528adafab88221a2221eee0ab20'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-57_cope1.nii.gz', 'https://osf.io/download/65c5fdad3280d80cdfa3acc1/', 1, 853805, '2115cf109760f4aed2f3b4875280aed13b06cd8c7ec3fc54e299491c34442380'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-58_cope1.nii.gz', 'https://osf.io/download/65c5fdb035be200d6fa4ff8e/', 1, 857392, 'bb74e36c2b9c06b4e5bc5e1c61a8eab1aa452d94cebe708b52f03c9f792448da'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-59_cope1.nii.gz', 'https://osf.io/download/65c5fdb03280d80ce0a3acf8/', 1, 812762, '48ceff379f478b02aefd8d124904489defe0c2880bbe3b68caea48f9d543ce90'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-60_cope1.nii.gz', 'https://osf.io/download/65c5fdb33280d80cdfa3accc/', 1, 821456, '9624c77419c28958f9922203c32bb4f98c10c146bf47a52ff3b0f077f68407f9'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-61_cope1.nii.gz', 'https://osf.io/download/65c5fdb21a30ef0d5fc33d98/', 1, 844161, '46e6adb28e8189820f26b72a4aa7efb08e8154e51b9edd346ce0f748f78df5b6'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-62_cope1.nii.gz', 'https://osf.io/download/65c5fdb2435c450cd0da7e48/', 1, 842905, 'bfe3d4a125ea4b394c61210c534a3cfc1b1fbb96a0d6c40d354eee8916b12fe1'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-04_cope2.nii.gz', 'https://osf.io/download/65c5fddb1a30ef0d5fc33dd5/', 1, 785824, '0abd6f9640a49fc2e4b87259dbcb7ca6bccb8e478cfc3687389628223e8144fc'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-05_cope2.nii.gz', 'https://osf.io/download/65c5fddc35be200d6fa4ffd4/', 1, 815915, 'f09f86950c6b633ca8bdc3303263cfdc010aa1585f65b657860d6910ee870370'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-06_cope2.nii.gz', 'https://osf.io/download/65c5fdde1a30ef0d5fc33dda/', 1, 821005, 'e18516312604fdaf2b9931d9e6d71d8dc1248a4ced265227b81af2852cb65d4b'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-08_cope2.nii.gz', 'https://osf.io/download/65c5fddb435c450ccfda7b4a/', 1, 800704, 'd1626a1d61492c2034374da68974d3cf72fe39e7b0c95e0423761c01f5ca6e9a'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-09_cope2.nii.gz', 'https://osf.io/download/65c5fddc1a30ef0d5fc33dd8/', 1, 764817, 'd530ac0a3f69a0ed571fd6ea0896918590e52b3e0ab4475c40ce9ff1c34acead'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-10_cope2.nii.gz', 'https://osf.io/download/65c5fddf3280d80cdaa3b1ec/', 1, 827581, 'c3582a637e86b5e862febfc1611b7cab3b0ec8bdc9137b0aedd21bde8ee473ad'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-11_cope2.nii.gz', 'https://osf.io/download/65c5fde21a30ef0d5fc33dde/', 1, 760370, 'f8ed6df56539bb6d3be624d8127c0c7e6f55ce08d7d310c0080d4855153cc07a'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-12_cope2.nii.gz', 'https://osf.io/download/65c5fde1435c450ccfda7b4e/', 1, 855464, 'ca9609a558a20aa78cf14ec4c44925183a3ee3ee834d0384a8dac25cbdbd8e8c'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-13_cope2.nii.gz', 'https://osf.io/download/65c5fde11a30ef0d4dc34af3/', 1, 834872, 'a57303c8bd3e7e5337b6c14b097df658637eda074aadf961a8c1294c9d6f628b'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-14_cope2.nii.gz', 'https://osf.io/download/65c5fde43280d80cdaa3b1ee/', 1, 817493, 'db8f4272cf65fb04abf1f75bda054cd24287fb0988e749b235a234de2f597d49'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-15_cope2.nii.gz', 'https://osf.io/download/65c5fde435be200d69a5000e/', 1, 797811, '0f563ff2231250984335ec34b8dc5e02f5b915bca11678c749f0998840a845cb'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-16_cope2.nii.gz', 'https://osf.io/download/65c5fde49b32ca0db197ee00/', 1, 847411, '07c7eb9435e2f1c43fe0e66874d21d71f335c9462a8dace714364a02ba02fbd9'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-17_cope2.nii.gz', 'https://osf.io/download/65c5fde73280d80ce0a3ad28/', 1, 791487, '0de59fd66c34fc00f3f785398ef5d1393b08e1c7a6b08c4fb1338b5a3c2de0fd'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-18_cope2.nii.gz', 'https://osf.io/download/65c5fde735be200d6fa4ffe7/', 1, 858796, 'b98899b10a3dee56ea627ba9bda35281cd0811dadc9f525fb3f5439348ffb1e5'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-19_cope2.nii.gz', 'https://osf.io/download/65c5fdec9b32ca0da697f41e/', 1, 824550, 'f6e6abfd1e1a6eb09e36ebae390baa2d8b3a53d58462feae4f3888eb28cd011d'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-20_cope2.nii.gz', 'https://osf.io/download/65c5fdea35be200d6ea4fed7/', 1, 868896, '145d73b918b3d17ebc6bd1a07bf5277f6d3f29970ab9362ec589afd8ab2dfe93'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-21_cope2.nii.gz', 'https://osf.io/download/65c5fde91a30ef0d5fc33df2/', 1, 867663, 'abbe596200115aeea371f17e197aea46410d72b940f231c5ebd93f8beed5fd11'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-22_cope2.nii.gz', 'https://osf.io/download/65c5fded435c450cd0da7ea2/', 1, 830653, 'f79ba56db49324acd900bd937f52598625aeb8f193fb12f05fa68f5b6c372450'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-24_cope2.nii.gz', 'https://osf.io/download/65c5fdeb435c450cd0da7e97/', 1, 896109, '8a93e1d92596e470e57a36f62d5ffcb15a86e00492848a89798afd53b5d05daf'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-27_cope2.nii.gz', 'https://osf.io/download/65c5fdf03280d80cdaa3b1f4/', 1, 775305, '889c0a785803886a8899a3b5dc4dc9a3a8ad8cd9b2b6656bd37d32fe2639117c'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-30_cope2.nii.gz', 'https://osf.io/download/65c5fdee435c450ccada78dc/', 1, 862094, 'e55720b4daff430c8a64afef746b229944625431778098e3269aad07df07b292'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-31_cope2.nii.gz', 'https://osf.io/download/65c5fdf09b32ca0db197ee0e/', 1, 804535, 'b2093a02e92096ba4f1741c434084fb08e7399bab564d0d43f5dab80e810febe'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-32_cope2.nii.gz', 'https://osf.io/download/65c5fdf09b32ca0da697f420/', 1, 852066, 'c16690928399d3676e2ca6f2db12a76ba20f8dd0cfcbce1a7229560f80965687'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-33_cope2.nii.gz', 'https://osf.io/download/65c5fdf1435c450ccada78de/', 1, 809769, '948429612af58d0be21e21e7c1b443020c558f3024c6d3f4eb2f82ae6c4b45f3'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-34_cope2.nii.gz', 'https://osf.io/download/65c5fdf33280d80cdfa3ace3/', 1, 842839, '5a1f008395af10d8adcd7ee8bcc3e2d16e91776c0b26b8b33587fb59e2534058'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-36_cope2.nii.gz', 'https://osf.io/download/65c5fdf69b32ca0db197ee16/', 1, 818572, 'a5eec18cb7c4f72df780f5d0653d2914eb04d58a45732fdde94f19ee1f862c61'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-37_cope2.nii.gz', 'https://osf.io/download/stzw5/', 1, 812876, 'e8ef30e9d5bf205813978a37a657f35de38dee255769f4d83fe69e25cbc1c55e'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-38_cope2.nii.gz', 'https://osf.io/download/65c5fdf735be200d6fa4fffa/', 1, 800484, '0d3a9c8c88e4a2a6a2109c87713376b22d490d51473a8f2a4beaa50e5f5124e9'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-39_cope2.nii.gz', 'https://osf.io/download/65c5fdf79b32ca0da697f422/', 1, 822804, '6d566579ea421d6b21efe6d7e6ef1ba58825cef554ee4bf67568abf02454d59e'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-41_cope2.nii.gz', 'https://osf.io/download/65c5fdf635be200d6ea4fee2/', 1, 837626, '146717bf24a34770109f5b7728b5c3d05533356de57da58ae0957ff82d913f80'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-42_cope2.nii.gz', 'https://osf.io/download/65c5fdf89b32ca0da797f751/', 1, 778313, 'ed4f80ef85620220747a415ff0b9660668860a6e5207ae4c7734aebe8b9721eb'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-43_cope2.nii.gz', 'https://osf.io/download/65c5fdf9435c450ccada78e0/', 1, 738030, '4f3d7e91b79a20ba166764be5983d01a5b0345a1caebe9f33cb8574cd6fa3b58'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-44_cope2.nii.gz', 'https://osf.io/download/65c5fdfc3280d80cdaa3b1f8/', 1, 795309, 'e8fcb456825ab4c1a53078cbef7251d368981e5e0fb3203e9f5c88f291e03b5c'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-45_cope2.nii.gz', 'https://osf.io/download/65c5fdfb9b32ca0da797f755/', 1, 888239, '1477365f51818139870b9aab20e3fb0ffdca1f3194e5b49f7693913060113765'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-46_cope2.nii.gz', 'https://osf.io/download/65c5fdfc3280d80cd9a3af9e/', 1, 841607, '39eb9dfe90dbc4dc5244a9a4e350c7fac3cf67a5ca9ba9507f5103005740ea30'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-47_cope2.nii.gz', 'https://osf.io/download/65c5fdfd435c450cd0da7ead/', 1, 856363, '2548e0aa1c7aefd161af3a44c350b4965a15aa834d8791ae9f46fb583b44371c'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-48_cope2.nii.gz', 'https://osf.io/download/65c5fdff1a30ef0d4dc34afd/', 1, 786392, 'e37dd52b55989445777d7cf66402f279886a79defd30ec2f7121bc12bf7705d5'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-49_cope2.nii.gz', 'https://osf.io/download/65c5fe00435c450cd0da7eb1/', 1, 782067, '8ff102cda1a4df2d8f863d559e2ec10228135c6cc2664225cc34f3c58c6eab46'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-50_cope2.nii.gz', 'https://osf.io/download/65c5fe009b32ca0dac97ef1b/', 1, 838958, '0503418efe617397323a020eb1d142d1fc3906b030510d2cde67f813449da4af'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-51_cope2.nii.gz', 'https://osf.io/download/65c5fe033280d80cdfa3acef/', 1, 824021, '838478941c6d9f6a7a4f0db981abdf4b2251c7951939a3ca087572e647cfe03c'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-52_cope2.nii.gz', 'https://osf.io/download/65c5fe013280d80cd9a3afa6/', 1, 846705, '0ea0956915ceb4b64ee7253b6d8a5e2f9a9c48297076222077804ba279bdb9ac'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-53_cope2.nii.gz', 'https://osf.io/download/65c5fe049b32ca0da697f424/', 1, 843736, 'fa3042737e6d1ff272a0709bd33eac2e6f505677b6b9e2777e32cabe03e65381'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-54_cope2.nii.gz', 'https://osf.io/download/65c5fe039b32ca0dac97ef22/', 1, 874368, 'e5029a9eef96c8b681cd0f068bdec129f16605de0b08091a03d1767d7a1e25ee'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-55_cope2.nii.gz', 'https://osf.io/download/65c5fe05435c450cd0da7ebc/', 1, 817196, 'e0782bcafae773d479b3d5476db3911ca8eefa96d02c66257795d8f794d5e5d7'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-56_cope2.nii.gz', 'https://osf.io/download/65c5fe07435c450ccfda7b64/', 1, 792561, 'd104afbe007ad7ee5bad2064f4df0a47301b71b3d9c374d5bc38bdaf53d36735'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-57_cope2.nii.gz', 'https://osf.io/download/65c5fe073280d80cdfa3acf3/', 1, 851589, 'b74d7cb99a10a404520ff8d04a751a2321038f05a9294cffa3d9d90cc587db1b'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-58_cope2.nii.gz', 'https://osf.io/download/65c5fe089b32ca0dac97ef24/', 1, 852861, 'c1629712cca7b26629ab10a2fb29a510d153a159e58d6a70595aa5e316c96700'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-59_cope2.nii.gz', 'https://osf.io/download/65c5fe09435c450cc9da7742/', 1, 804281, '9b95351625eb4cfbe998f36bc3e97de34714c91865a63892104ce8b2f2d34941'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-60_cope2.nii.gz', 'https://osf.io/download/65c5fe0a435c450ccfda7b66/', 1, 818010, '0265541862d5f0ddbc91704ca58bc6f82708b1d173f786131bf12d3beeb8ca52'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-61_cope2.nii.gz', 'https://osf.io/download/65c5fe0c9b32ca0dac97ef26/', 1, 843548, 'dcde0d8ccd38d54a70607a013954860bd4e51ab0748ea1bad3083f06e6aa5cda'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-62_cope2.nii.gz', 'https://osf.io/download/65c5fe0e3280d80cd4a3b032/', 1, 851659, 'fba391ca8e205f1d15244cc3405405e6b16fea7d3db0dfb5827c6934f5ce183a'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-04_cope3.nii.gz', 'https://osf.io/download/65c5fe4135be200d6fa5005c/', 1, 781648, '04d31416662a1dbcd6d3241f2d6aaf380139dee56d18a17763457f60de769730'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-05_cope3.nii.gz', 'https://osf.io/download/65c5fe413280d80cdaa3b21a/', 1, 813749, '25aad2d93a629d3337c9e71d0df39bd612829ac4868dc0c0519d921d29b20a0c'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-06_cope3.nii.gz', 'https://osf.io/download/65c5fe411a30ef0d56c34918/', 1, 817929, 'cd9c1189232413bcc6d4629f2c4fa17033f31452e4aa8bef47451dd642da9058'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-08_cope3.nii.gz', 'https://osf.io/download/65c5fe0e3280d80cdaa3b203/', 1, 791943, '6c39e27388554280a46ea6056636e13f341855a5c18f8999a79401b1a0197725'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-09_cope3.nii.gz', 'https://osf.io/download/65c5fe0f3280d80ce0a3ad40/', 1, 761457, 'c9155df1ada148ae10c57285ed43b8106e8fcf26fb5e882f559898a5fbdca62b'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-10_cope3.nii.gz', 'https://osf.io/download/65c5fe103280d80ce0a3ad42/', 1, 826247, 'bfe3227cb51c13b6cacf757360c861d9a5c185b7d15edba3219f9a87b624708f'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-11_cope3.nii.gz', 'https://osf.io/download/65c5fe123280d80ce0a3ad46/', 1, 760034, '493c498e133a64ca2459a3f5de90b89a66389ead0b561031c2eb868bcbc01c9a'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-12_cope3.nii.gz', 'https://osf.io/download/65c5fe123280d80ce0a3ad48/', 1, 850525, 'd54779c35bea14f70e3905e26d0eba80498eece21b8fe9397b1fe12eaf8da2d6'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-13_cope3.nii.gz', 'https://osf.io/download/65c5fe1535be200d61a506c4/', 1, 836368, 'f4c7cae76c7a0395145fcd84540eef360853378bc4273111eedb07695882db6e'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-14_cope3.nii.gz', 'https://osf.io/download/65c5fe153280d80cdaa3b20d/', 1, 818092, '30d74282186658a9e7e2584802981a8129413c3c6e91db90c1f9ab163eeb5e1d'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-15_cope3.nii.gz', 'https://osf.io/download/65c5fe149b32ca0dac97ef34/', 1, 797202, 'e23dc0ec5ba923cc9ed7cb90f1fbcf7803e0465198a3b3c333be0c5b932c27f7'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-16_cope3.nii.gz', 'https://osf.io/download/65c5fe179b32ca0dac97ef36/', 1, 852342, 'b18f670b30befb1b81e7e977a8ce8a998261796608d4876f930df90c0b39b20e'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-17_cope3.nii.gz', 'https://osf.io/download/65c5fe189b32ca0dac97ef39/', 1, 787777, 'a7fa442a2115f67137200945b8a3f4e452f965d3e4abe84a40ae973770e284f8'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-18_cope3.nii.gz', 'https://osf.io/download/65c5fe191a30ef0d56c3490a/', 1, 859514, 'c930084624dea043a64de751f0b498d0547b931079263628fe0fbdaa0b982a3b'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-19_cope3.nii.gz', 'https://osf.io/download/8qxat/', 1, 834980, '0d19414c8e39cf9961fbd3eae9c89c926f4470075e1ff2ac387b1a367ecb71f3'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-20_cope3.nii.gz', 'https://osf.io/download/65c5fe1b9b32ca0db197ee47/', 1, 861834, '8561d7851395992e8bb79a21b374c1b5ba27054c02cdc49920717df459c5db3a'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-21_cope3.nii.gz', 'https://osf.io/download/65c5fe1d435c450ccfda7b80/', 1, 870302, 'bd74e4ae7048101bbae906064b6dfcaa3ef236ba37223b516c87aed8d09a3c7e'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-22_cope3.nii.gz', 'https://osf.io/download/65c5fe1c35be200d6fa50031/', 1, 831737, 'bd3798befe2b47b9acef13d5ce13e2475edd2aef2bcb8c51b6ef767ef7000edc'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-24_cope3.nii.gz', 'https://osf.io/download/65c5fe1e9b32ca0da197f508/', 1, 897498, '48c0aa5eb569ba5b5c4847b514c349f9955760fc05bafeaa7fe8afb31cf07900'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-27_cope3.nii.gz', 'https://osf.io/download/65c5fe1e9b32ca0da797f79b/', 1, 777677, 'a852ea535ce63435c950ccc4c00223f5a5b2e4e8d1339806750ddd48cafe4d84'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-30_cope3.nii.gz', 'https://osf.io/download/65c5fe213280d80ce0a3ad51/', 1, 859517, '3cda57508bc33a9921b131bd3d6cfbb7726b1ddf88dd9efe5ef9341ccb0c4d72'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-31_cope3.nii.gz', 'https://osf.io/download/65c5fe239b32ca0da797f79d/', 1, 806015, 'be3e7fb86e597e3d659b39a1f4f71291aabdd19335fd0df62edbc827b102035b'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-32_cope3.nii.gz', 'https://osf.io/download/65c5fe233280d80cdfa3ad05/', 1, 849624, 'ae532e93308d0f62df14c3f6c2a5cb4adf24a3b34736b7272da75586bcf1667f'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-33_cope3.nii.gz', 'https://osf.io/download/65c5fe24435c450cd0da7ee4/', 1, 808517, 'bb21359189605b2f90a6e5086e0ec5c3a9be663f138ec5ff5f27dbd4a0c1fb38'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-34_cope3.nii.gz', 'https://osf.io/download/65c5fe22435c450ccada78f2/', 1, 823669, 'ccc39dc60b8c5baa499479f52b9eb50a3236420bc506a7f985f437bf85e10530'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-36_cope3.nii.gz', 'https://osf.io/download/65c5fe2535be200d69a5002b/', 1, 821012, 'a7c1a7a82120e81adb6518e2c10608616a082c76f81431d5530524832c14d3eb'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-37_cope3.nii.gz', 'https://osf.io/download/65c5fe279b32ca0da197f50a/', 1, 813199, 'e4ec05cba2bc4e42ba413e99eed0fea540d7f4d494d9ab9f3321e961a4904ecb'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-38_cope3.nii.gz', 'https://osf.io/download/65c5fe293280d80cdfa3ad0a/', 1, 800728, 'aac875a6791799f38b208de2bd2b72432678bf8400af4c0724a2168a51e9053e'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-39_cope3.nii.gz', 'https://osf.io/download/65c5fe291a30ef0d4dc34b11/', 1, 820956, '4c4db7c8899815899f89d6d7cae75e438ae75275bae3380a394b8122aca51ed7'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-41_cope3.nii.gz', 'https://osf.io/download/65c5fe2835be200d6fa50038/', 1, 836716, '8cd94077c8c093b17b4c8281f8151c16e7f3f80c12742f37cce4f89e53ed4ae2'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-42_cope3.nii.gz', 'https://osf.io/download/65c5fe2c35be200d6fa5003c/', 1, 776788, 'cd2940857d61ce867812ed499a81bbb2d588c960b5d793f65625861aa7a4fc08'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-43_cope3.nii.gz', 'https://osf.io/download/65c5fe2c1a30ef0d56c3490e/', 1, 743551, '3e71cad6438a3839136370fa61cc23ba6627c6f4fd61f421d621954f5e00c564'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-44_cope3.nii.gz', 'https://osf.io/download/65c5fe2d3280d80cdfa3ad0e/', 1, 797164, 'cf6ca7e4b7049390bebf0e7197aa8bea73f341e80648f5f9bcf7a3d6d501675c'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-45_cope3.nii.gz', 'https://osf.io/download/65c5fe2e3280d80cdaa3b214/', 1, 893006, '208c2512e51ea70d94f57f70e613e9392a1245a5b6a5f8ccd1e033033e12ada0'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-46_cope3.nii.gz', 'https://osf.io/download/65c5fe2d35be200d6fa5003e/', 1, 846243, 'f99d5de7fd30d631ce7689f4746d7fe4cfb42bf6cd8fe23562f7ece8494c95b2'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-47_cope3.nii.gz', 'https://osf.io/download/65c5fe309b32ca0dac97efcf/', 1, 855003, 'd5ad9d474f2237549a4403ff8f603c0070d34f00e0dd01c8dc5aed1788064f17'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-48_cope3.nii.gz', 'https://osf.io/download/65c5fe30435c450cd0da7f71/', 1, 785117, 'ebca5ed795f2eb617b8b53e4e4159e2f97c2f94ad3acd25db8063382ebf7d92e'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-49_cope3.nii.gz', 'https://osf.io/download/65c5fe329b32ca0dac97efd1/', 1, 781177, '553b6ae4ee3c03a1006e91e038b6b73e366f6110cca04c34336452ee0fe950d2'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-50_cope3.nii.gz', 'https://osf.io/download/65c5fe311a30ef0d57c34a49/', 1, 834093, 'b4868454ee3442d1ad49c12882e60426dc6369039a1788aa0f10d664097d19c3'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-51_cope3.nii.gz', 'https://osf.io/download/65c5fe34435c450cd8da7393/', 1, 832939, 'a6be05c4ce4be34da7254e9471cc117e25084e5fe21bd42a18ef1dd1cfdfb62e'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-52_cope3.nii.gz', 'https://osf.io/download/65c5fe349b32ca0da097f3a8/', 1, 842602, '7cfeffdf0cc2fa4a95377e2e5ef586f367848431b1084b2fe47ae0bca99491b7'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-53_cope3.nii.gz', 'https://osf.io/download/65c5fe363280d80ce0a3ade4/', 1, 837531, 'fdded1d94e6b2ed0eadfeb2b4706c142df59cc45c9658a0104c68d1ea9c4594a'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-54_cope3.nii.gz', 'https://osf.io/download/65c5fe371a30ef0d4dc34b98/', 1, 871449, 'c773c3a6642aa58c0e9af598349ee24960568275c8e7978d5a8a5b4264994671'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-55_cope3.nii.gz', 'https://osf.io/download/wjshn/', 1, 814398, '0688e19236af59edb47ad7110497b721af5f44b273d2ec80f8ba2bafee9d20dd'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-56_cope3.nii.gz', 'https://osf.io/download/65c5fe3835be200d6ea4ff13/', 1, 783792, '2398cabb96f2e8151e7635f452e5213e73e527f98ecbbb802a62a80fe7e3a111'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-57_cope3.nii.gz', 'https://osf.io/download/h6bx3/', 1, 854314, 'ecb95ac2eb4646ab53a4e481b03cad831d515e4ebe25786edda45c6d087d8405'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-58_cope3.nii.gz', 'https://osf.io/download/cmwhj/', 1, 857412, 'ce6a5ceb03f873668ceb32de71b92df2faad77a6386e807fecae8c7bb358459e'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-59_cope3.nii.gz', 'https://osf.io/download/65c5fe3c3280d80cd4a3b0bf/', 1, 811373, '39507dd9e642fe103be6c0c3fa551872883184ce9ffde92c5b3648e1f4635645'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-60_cope3.nii.gz', 'https://osf.io/download/65c5fe3c3280d80cdfa3ad17/', 1, 820493, '18a98a771bf249f4f22ba6b2174aefce2dbf99694e11652b04cad7c58a256d11'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-61_cope3.nii.gz', 'https://osf.io/download/65c5fe3c9b32ca0da197f512/', 1, 842257, '3d96f5a0cab5e41554f3e987e5408260fd9caa7e8150542cfe0eb6303b8241c1'),
    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-62_cope3.nii.gz', 'https://osf.io/download/65c5fe3f35be200d6fa50058/', 1, 850760, 'acb2b433ae71981e988177af3f84d6b86f87ae5307db75c8a304385c81725e1e'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-04_func-mask.nii.gz', 'https://osf.io/download/65c5fe421a30ef0d5fc33e58/', 1, 17602, '4ae2c19f50ad16f78c19555c711d97f5e594576269c8bceb13f8a6a1eb40d06c'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-05_func-mask.nii.gz', 'https://osf.io/download/tpnh6/', 1, 18679, 'c2bf23a5c26ca485a3fc05717ddab927c66ec19362ab86e8fd7a7577c9839d6f'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-06_func-mask.nii.gz', 'https://osf.io/download/65c5fe453280d80ce0a3adf2/', 1, 19317, '8a2de3b5471752fec5c04fe732e7c6f961610e84106231ae44f072e99eb98c8b'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-08_func-mask.nii.gz', 'https://osf.io/download/65c5fe44435c450cd7da7395/', 1, 18202, '3074b5690494fab7cc08394a177e35834569773b05b20222bfdb55200f5542ac'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-09_func-mask.nii.gz', 'https://osf.io/download/65c5fe451a30ef0d57c34a68/', 1, 17352, 'e0bc82b3ce8c8c14ca5603817892f07878564fc93b4fb1294530ddebcf9800ff'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-10_func-mask.nii.gz', 'https://osf.io/download/65c5fe469b32ca0dac97efe0/', 1, 18448, '7dd55de1d10cea10fe8c9cf28bec88fa80ae20fc670e681c80118646516023b7'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-11_func-mask.nii.gz', 'https://osf.io/download/65c5fe461a30ef0d56c3491c/', 1, 17556, 'bc462c26cb53124ca77659c2a80b832bc6bcef43a640311c35be08e18383641b'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-12_func-mask.nii.gz', 'https://osf.io/download/65c5fe4735be200d6fa50060/', 1, 19278, '740c37c8c7a3df743d91f006e3ec66f75e4e9a36d2c63e4e4e6236caad99880a'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-13_func-mask.nii.gz', 'https://osf.io/download/65c5fe4a435c450ccfda7b94/', 1, 18474, '4e50ba569ec58cc41bb35fa14ca8bc414ed5ac2c7125282891f80c9ebbbdca1c'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-14_func-mask.nii.gz', 'https://osf.io/download/65c5fe4b35be200d6ea4ff37/', 1, 18717, '21542a4cb0b5739c1f6e42819442ae24666b346998b5659afbad39a09f1dcd7d'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-15_func-mask.nii.gz', 'https://osf.io/download/65c5fe483280d80cdaa3b21e/', 1, 18130, 'b5f6babc84f9483b6e6b6330ff171d6ccff7e5d4b2bbd3edb7e6e64a6f1df0e9'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-16_func-mask.nii.gz', 'https://osf.io/download/65c5fe4a35be200d6ea4ff35/', 1, 18653, '1b62f4f861c6dc1c74a89c0447f1a47da6ace9dd8553de6a894907233180dc8a'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-17_func-mask.nii.gz', 'https://osf.io/download/65c5fe4b9b32ca0dac97efe2/', 1, 17680, '53208b4c42b1cbad2073e90771586501a671588a6f29fb0790e16367332f4b29'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-18_func-mask.nii.gz', 'https://osf.io/download/65c5fe4c1a30ef0d4dc34ba8/', 1, 18745, '402045549730891034b046af05426bf937ba0584a65c9a239a7d07ed2a842232'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-19_func-mask.nii.gz', 'https://osf.io/download/65c5fe4e1a30ef0d5fc33e65/', 1, 18413, '9e381f279999d439164b8bfee36fdf9a38b4a551fc8030869f1cc77a213a0ff0'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-20_func-mask.nii.gz', 'https://osf.io/download/65c5fe4c435c450cd0da7f81/', 1, 18768, 'dfd8d4565cae233886ba8cfc392ea11ed78c5fe51e0da241dad9df33d7254be0'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-21_func-mask.nii.gz', 'https://osf.io/download/65c5fe4f1a30ef0d57c34a72/', 1, 19097, 'd7f16976d8f962a30877d638a679d6309d6e847c436b15d026f3ee1639c83cd2'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-22_func-mask.nii.gz', 'https://osf.io/download/65c5fe4e1a30ef0d57c34a70/', 1, 17930, '221fc2d284be3e4a51a8c4ec868da6d901ed9bb57713d87cb483a89828deecb1'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-24_func-mask.nii.gz', 'https://osf.io/download/65c5fe503280d80cdfa3ad26/', 1, 19327, 'fd65dc7d2ea0ef25cd42fa82dbfab35ffe5b0353970fbd8bb39bd3f0a43d55a8'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-27_func-mask.nii.gz', 'https://osf.io/download/65c5fe511a30ef0d4dc34bae/', 1, 17871, '57cdd3f33e3bd2038aaab229222e68ab5ee5bbf21b9a78d81afa545b23f72e3d'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-30_func-mask.nii.gz', 'https://osf.io/download/65c5fe521a30ef0d5fc33e6f/', 1, 19009, '02d6e46271177fc9f337fb4ee9325a2dcedceeb73cc2a60a3868f26484c600d6'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-31_func-mask.nii.gz', 'https://osf.io/download/65c5fe5235be200d5ca507e6/', 1, 17951, '5eb74eedcf6aa868787bccbb6f8801b73d01cd72b2fe242e8455d4bcead261a8'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-32_func-mask.nii.gz', 'https://osf.io/download/65c5fe51435c450ccada78f8/', 1, 18225, '0c1f0299583cca4aca2ad8a5ee9017c127f788003580b16a22877c145b700743'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-33_func-mask.nii.gz', 'https://osf.io/download/65c5fe54435c450ccfda7b9a/', 1, 17925, '6069e411af55b7722f307f4104dfd342619ceaf79e663d7d024e4d43e126498f'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-34_func-mask.nii.gz', 'https://osf.io/download/q2ejy/', 1, 18587, '71661b73ec6cfa7a891964280f43ccda09012b98e6d1a80634837e345eb7e825'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-36_func-mask.nii.gz', 'https://osf.io/download/65c5fe589b32ca0dac97efea/', 1, 18323, '1b530e181f6f2db78ec33bf0783388a01577b04657024b464c8cd729686e711d'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-37_func-mask.nii.gz', 'https://osf.io/download/65c5fe563280d80ce0a3adfd/', 1, 17789, '0bd5ffdbeadca0b3fc4e3bf1cc93c8a6b14c3eb81f4b9677c0fdcefee8b173d4'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-38_func-mask.nii.gz', 'https://osf.io/download/65c5fe56435c450cd0da7f88/', 1, 18446, '7ddff63fe0d2a2d913b49d3a102eed8f3cc3a5a84454519f186d86c67a0bd5ff'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-39_func-mask.nii.gz', 'https://osf.io/download/65c5fe57435c450ccada78fa/', 1, 18378, 'f5890d9fb28b9d13b9623cc2e7d1cbc67a980c97e6fd68a3246582e79b3b5d7e'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-41_func-mask.nii.gz', 'https://osf.io/download/65c5fe581a30ef0d57c34a79/', 1, 18192, '2e57a87c8ff70f419845989b39ddef7e8cc7d06666c7d377b0e10aa2a68b74e7'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-42_func-mask.nii.gz', 'https://osf.io/download/65c5fe593280d80ce0a3ae01/', 1, 17973, 'e1e8396f5d0b0f258aaa8b133fea770b7c45ae592969dcf45317c65369702356'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-43_func-mask.nii.gz', 'https://osf.io/download/65c5fe5b35be200d6fa50081/', 1, 17876, '9ad78bc1f5d9d463c7eaa710a99f7ae2e1b17ca5901aed19f3f187bee717fc0a'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-44_func-mask.nii.gz', 'https://osf.io/download/65c5fe5b9b32ca0dac97efee/', 1, 18212, 'b7fd96b2dc6d96fff41910e54f55dfee1a296148fcd63844f2664aabcb2d0b16'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-45_func-mask.nii.gz', 'https://osf.io/download/65c5fe5d1a30ef0d5fc33e75/', 1, 19132, 'c69e5983458c09b562b8f5ac261331fa3055959cbf94a153788e1c3f540da5cc'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-46_func-mask.nii.gz', 'https://osf.io/download/65c5fe5d9b32ca0dac97eff2/', 1, 18648, '283e90d4965dfca10d4033ebfdad7dbeb06842ecbb55d195a2d334572c685469'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-47_func-mask.nii.gz', 'https://osf.io/download/65c5fe5d35be200d68a4ff62/', 1, 18433, '2549a3a438dff4833c721ec57d936a535270f6f5f13278b513552eb9389fc4f5'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-48_func-mask.nii.gz', 'https://osf.io/download/65c5fe6135be200d6fa5008e/', 1, 18103, '21cf74eaea46d65e51b6598cedb526f28c5fc33a488a06001939a11be98717a6'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-49_func-mask.nii.gz', 'https://osf.io/download/65c5fe5e35be200d6ea4ff3b/', 1, 18401, 'ffec76ab0e3b1532e303101d63d3d1cc4d1d78af60b623613d1b45fb0b3e3203'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-50_func-mask.nii.gz', 'https://osf.io/download/65c5fe6035be200d68a4ff64/', 1, 18749, 'e1873a8535d96aacf9ff52ffbc4ab17c6e70b86129ec8e6eccfe89670c6e0f89'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-51_func-mask.nii.gz', 'https://osf.io/download/65c5fe619b32ca0da697f44b/', 1, 18677, '18e60b0962898dc800d34f37f77582aadb4c1d05615546bc9ef1d417edd10db4'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-52_func-mask.nii.gz', 'https://osf.io/download/65c5fe5f1a30ef0d5fc33e79/', 1, 18592, 'e56f8b0a993ddc93e8da282dfcd7a45dde9d9fcb80274386f71fbf6d25d6b5aa'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-53_func-mask.nii.gz', 'https://osf.io/download/65c5fe621a30ef0d56c34928/', 1, 18819, 'b42af94d69b70fe3b2f36702b13a89d14021691241e33ff6388a804a2d9b03c8'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-54_func-mask.nii.gz', 'https://osf.io/download/wfzjk/', 1, 19784, '31544b1a80aff8d4cc8805f6f2e9d9dd96b5b3f17744d7112ddcdb6e83a12775'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-55_func-mask.nii.gz', 'https://osf.io/download/65c5fe633280d80cdfa3ad3e/', 1, 18368, '0f2700025dc53dbfe19ddc8767d7d9fedb104bc02dfce5181182167219a7abc8'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-56_func-mask.nii.gz', 'https://osf.io/download/fj9yc/', 1, 17564, 'a9a54d6a593d2838bffdac5eb4039535b8c116f701b41cf201d8564988e921a7'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-57_func-mask.nii.gz', 'https://osf.io/download/65c5fe6535be200d6ea4ff46/', 1, 18816, '8c25d2b733f0566e7a1bc4cdde2c8773c2f6f1c22fdd093872e48cc79b9e11fa'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-58_func-mask.nii.gz', 'https://osf.io/download/65c5fe651a30ef0d56c3492d/', 1, 19125, '266ac4744dd099c7da4742364dcb7c3e178704e1f6f968c900c4f5256eaa8261'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-59_func-mask.nii.gz', 'https://osf.io/download/65c5fe671a30ef0d4dc34bb0/', 1, 18988, 'cc7c324c2bf8cb5e4a342298635af37f4604139dea660e7022389976303b4173'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-60_func-mask.nii.gz', 'https://osf.io/download/65c5fe681a30ef0d56c3492f/', 1, 18651, 'b6c3d3c77703ea77ea7b02486ce44cd3f0e7880ebd3a266cfa1c5729917af7a6'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-61_func-mask.nii.gz', 'https://osf.io/download/65c5fe6735be200d6fa50092/', 1, 18504, 'b45f2334fc1c160f16b34b455ac37db2a976e71304b450d097b664f3f304bb40'),
    ('Data/fMRI/subj-level-stat-maps/sync/subj-masks/sub-62_func-mask.nii.gz', 'https://osf.io/download/65c5fe683280d80cdfa3ad46/', 1, 18783, '2cbc721dbba0098a248bd1e79b6ab62b45652ba0144e7fee316f1f95e9dc5d69'),
    ('Scripts/preproc_analysis/behav/1_obs_csv_preproc_PART-1.R', 'https://osf.io/download/zctgx/', 1, 14166, '4e082f71b65fcd55261bcc66cc3143dbf3cb3c92d97aa4b7f56076f235d017a7'),
    ('Scripts/preproc_analysis/behav/2a_loop-through-files_OBS-movie-filtering.bash', 'https://osf.io/download/a35bq/', 1, 146, 'c4ca7fd4ecadc0598da39b33e4a8e161290910cb2889b76eb77528ab47597a71'),
    ('Scripts/preproc_analysis/behav/3_obs_csv_preproc_PART-2.R', 'https://osf.io/download/y2gn9/', 1, 12809, '2c63758723fb1ec45400321bfc32c0c5572ebb6dc23714ffd03fd87f6cdf89fd'),
    ('Scripts/preproc_analysis/behav/4_brms_analysis.R', 'https://osf.io/download/w5zcx/', 1, 6081, '34c6f2069c84cdfe62fd346c3a69599e92022d1e87a111c59501a4c33fafbc72'),
    ('Scripts/preproc_analysis/behav/README.txt', 'https://osf.io/download/ue7qb/', 1, 1476, '42d19f3db67642ca595fd51e95eef001a70acff13fdb0a204b6878ce3e0e7085'),
    ('Scripts/preproc_analysis/behav/obs_stim_sync_values.csv', 'https://osf.io/download/k4gtw/', 1, 4136, '16ff09ede2f1df29f6013f687805cd8b62d1881db8a6c5aa49f9fd8ebe879555'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/ctrl/6a_group-level_ctrl.sh', 'https://osf.io/download/65c6067a435c450ce4da7407/', 1, 107, '1e52ffeeda70614ebcb9dd3c23e8a3f180cf9fe4417f44e293d9aba4a4f8a8de'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/ctrl/6b_concatenate-inputs.bash', 'https://osf.io/download/65c606793280d80ce6a3aa0b/', 1, 3167, '4111e8ce1243b8ba87e5dcba2592259dcacb944a0105c04cc9352c5a0d99a0af'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/ctrl/6c_run_randomise.bash', 'https://osf.io/download/65c6067a9b32ca0db997ee3b/', 1, 585, '5ef937f39e38af40b3b1818f03c67597deb2fc070f65a0d92cdab2ab1826e5d7'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/ctrl/6d_get_randomise_output.bash', 'https://osf.io/download/65c6067a3280d80cdfa3b2fc/', 1, 872, '5eb904750bf21033fe23dfa58cce677dfb8390af5dcee285db9c2c158e515bd0'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/dyad-type/5a_group-level_exp-dt.sh', 'https://osf.io/download/65c606b535be200d77a50072/', 1, 188, '0ae53078a6bab6296b617aed5855990fbe1c22f0c950d912e25820c2a9c5a59c'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/dyad-type/5b_concatenate-inputs.bash', 'https://osf.io/download/65c606b69b32ca0db897ee64/', 1, 6628, '950791fb46620356a88e9bec8fb14181ac423b5d841e6d995d581a91b6329d7c'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/dyad-type/5c_run_randomise_ostt.bash', 'https://osf.io/download/65c606b61a30ef0d5fc3437d/', 1, 689, '46c34f615214320d36535d55eea0e3a5cd096d0f8008e5abde648091208c0076'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/dyad-type/5c_run_randomise_uptt.bash', 'https://osf.io/download/65c606ba1a30ef0d68c3421e/', 1, 860, '1f9f29b4a932b97e425a1e73472f75fa58279bda945bebcc651293623f6d1b28'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/dyad-type/5d_get_randomise_output_ostt.bash', 'https://osf.io/download/65c606b6435c450ce4da7441/', 1, 866, 'e9296d703d982fa728fb24a37fe0fa33c2662ed0b252e9d5c17867c7b7c04176'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/dyad-type/5d_get_randomise_output_uptt.bash', 'https://osf.io/download/65c606bd35be200d77a50080/', 1, 1610, 'e41a9b0d84773480afbe44f1976ec6a7de56aabc99abc15756474c33f2b3e40e'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/dyad-type/dyad-type.con', 'https://osf.io/download/65c606bd435c450ce4da744c/', 1, 206, 'b1def6c521e69c4e5902de54e3c4fb3d060b2fe538bb785344fc34e8e565cd75'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/dyad-type/dyad-type.mat', 'https://osf.io/download/65c606b91a30ef0d6dc33f4d/', 1, 1450, 'ca2ab7007a8fa57503c0f0f04692c08df5330b23473ed54e67a0bc904f74dfb4'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/dyad-type/dyad-type_pooled.con', 'https://osf.io/download/65c606bb1a30ef0d6ec33f93/', 1, 126, '6b41575e78eee45ac35022fd5f47aebd2b5a61b4f346f12c2bec4951b6d40c8a'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/dyad-type/dyad-type_pooled.mat', 'https://osf.io/download/65c606bf435c450cdfda73ca/', 1, 774, 'ff22b71ddaef3811a6e5d52714d5c9ed171d22333aeef0528b30fb04b5590448'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/4a_group-level_exp-sync.bash', 'https://osf.io/download/k3rtg/', 1, 188, '534b71f7861ad95dd6b55a2f27339eab1e2487a73c2b745123db6320e6ad5315'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/4b_concatenate-inputs.bash', 'https://osf.io/download/wn98g/', 1, 6115, '07baba6fdd7fd245fa72f1fdf806fbeede06016a65b57039727461e6542d58be'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/4c_run_randomise_ostt.bash', 'https://osf.io/download/d9pqt/', 1, 675, 'b4c41038031406e7c6660bb0e466a48815239825a6420fcbe556ce8c70bf4513'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/4c_run_randomise_uptt.bash', 'https://osf.io/download/w7nfq/', 1, 839, '414cad098ffa099c06d16bd5c507da5a38018e74e757fa08915530e6e4bd8f7d'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/4d_get_randomise_output_ostt.bash', 'https://osf.io/download/65c606cf1a30ef0d6dc33f52/', 1, 871, '073a82f0b375a1da45b2f7260aa4a97d6cfd314397aff9d7d5368e7fef1736fe'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/4d_get_randomise_output_uptt.bash', 'https://osf.io/download/65c606d31a30ef0d68c3422b/', 1, 1628, 'e7bbc381391114385d4dfd9152804b4aaa423c60db8066c3b30c57d453dcc844'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/sync.con', 'https://osf.io/download/65c606d235be200d77a5009e/', 1, 206, 'b1def6c521e69c4e5902de54e3c4fb3d060b2fe538bb785344fc34e8e565cd75'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/sync.mat', 'https://osf.io/download/65c606d335be200d68a50288/', 1, 1450, 'ca2ab7007a8fa57503c0f0f04692c08df5330b23473ed54e67a0bc904f74dfb4'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/sync_pooled.con', 'https://osf.io/download/65c606d53280d80ce7a3aacc/', 1, 126, '6b41575e78eee45ac35022fd5f47aebd2b5a61b4f346f12c2bec4951b6d40c8a'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/sync_pooled.mat', 'https://osf.io/download/65c606d6435c450ce4da7463/', 1, 774, 'ff22b71ddaef3811a6e5d52714d5c9ed171d22333aeef0528b30fb04b5590448'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/hyp/3a_group-level_hyp.bash', 'https://osf.io/download/9twb7/', 1, 97, '9c2d87b944b03705e5a4ebf976a7f5952484e0e72806d066dd23e46a9ac7a170'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/hyp/3b_concatenate-inputs.bash', 'https://osf.io/download/u8yc2/', 1, 3372, '2d403169548d80b86f724f45c262f224cf4edccd053167c831266ddb22169de5'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/hyp/3c_run_randomise_ostt.bash', 'https://osf.io/download/3rd9c/', 1, 690, '5178d73fd6fbd77bc0fd8d673bdf6b830163c04f6b026b464432794ada5bef08'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/hyp/3c_run_randomise_uptt.bash', 'https://osf.io/download/rpwqm/', 1, 758, '1b5d89a0a31051c1be6bcd29b4e2fe8736eb0e231c2d08e612e9427bd7d6a8ae'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/hyp/3d_get_randomise_output_ostt.bash', 'https://osf.io/download/hmr56/', 1, 872, 'ea603402121a95188637e1d1e896d8f0c045cecc0d79ea910fef07a87cb09e86'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/hyp/3d_get_randomise_output_uptt.bash', 'https://osf.io/download/g7tqw/', 1, 1628, 'e7bbc381391114385d4dfd9152804b4aaa423c60db8066c3b30c57d453dcc844'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/hyp/OBS_anat-mask_AON+occip-temp.nii.gz', 'https://osf.io/download/65c607089b32ca0db997ef11/', 1, 16265, 'fbd0c43f2c28345278501e313bc61840f993d5de459728a506cf52ed4b595e55'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/hyp/sync.con', 'https://osf.io/download/9umv4/', 1, 206, 'b1def6c521e69c4e5902de54e3c4fb3d060b2fe538bb785344fc34e8e565cd75'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/hyp/sync.mat', 'https://osf.io/download/8wcd9/', 1, 1450, 'ca2ab7007a8fa57503c0f0f04692c08df5330b23473ed54e67a0bc904f74dfb4'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/hyp/sync_pooled.con', 'https://osf.io/download/fzdky/', 1, 126, '6b41575e78eee45ac35022fd5f47aebd2b5a61b4f346f12c2bec4951b6d40c8a'),
    ('Scripts/preproc_analysis/fMRIanalysis/group-level/hyp/sync_pooled.mat', 'https://osf.io/download/29fbm/', 1, 774, 'ff22b71ddaef3811a6e5d52714d5c9ed171d22333aeef0528b30fb04b5590448'),
    ('Supplementary Data File/S5_supplfile_grey-matter.csv', 'https://osf.io/download/aj3vh/', 1, 23099, 'b872a80724d056e06aac40e30d5465be922fc70d738facc87f13b5f1b37a0642'),
    ('Supplementary Data File/S5_supplfile_white-matter.csv', 'https://osf.io/download/43skh/', 1, 23194, 'fed0cc98790bb46eb2652cf4c87aeb3451e5663a5d9f2844f9c8de6dc2743d11'),
]
_FILES = {m[0]: m for m in MANIFEST}

_HTTP = fsspec.filesystem("http")


def read_bytes(rel: str, tries: int = 10) -> bytes:
    """Read one file at its pinned version and check its SHA-256. OSF answers bursts of
    requests with 429 Too Many Requests, so a failed read is retried after a growing pause."""
    rel_, url, version, size, sha = _FILES[rel]
    for k in range(tries):
        try:
            with _HTTP.open(f"{url}?version={version}", block_size=2**20, size=size) as fh:
                data = fh.read()
            break
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(min(120, 5 * 2 ** k))
    if hashlib.sha256(data).hexdigest() != sha:
        raise ValueError(f"SHA-256 mismatch for {rel}")
    return data


def file_info(rel: str) -> dict:
    rel_, url, version, size, sha = _FILES[rel]
    return {"path": rel, "version": version, "size": size, "sha256": sha}


def read_csv(rel: str, **kw) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(read_bytes(rel)), **kw)


def read_text(rel: str) -> str:
    return read_bytes(rel).decode()


def read_nifti(rel: str) -> nib.Nifti1Image:
    return nib.Nifti1Image.from_bytes(gzip.decompress(read_bytes(rel)))


def paths(prefix: str) -> list[str]:
    return sorted(p for p in _FILES if p.startswith(prefix))


SUBJ = "Data/fMRI/subj-level-stat-maps/"
GROUP = "Data/fMRI/group-level-stat-maps/"
DESIGN = "Scripts/preproc_analysis/fMRIanalysis/group-level/"
ROI_MASK = DESIGN + "hyp/OBS_anat-mask_AON+occip-temp.nii.gz"


def subjects(model: str = "sync", cope: int = 1) -> list[str]:
    """Subject labels with a cope file, in the numeric order 3b/4b_concatenate-inputs.bash uses."""
    ps = paths(f"{SUBJ}{model}/cope{cope}/")
    return sorted((p.split("/")[-1].split("_")[0] for p in ps), key=lambda s: int(s[4:]))


def load_maps(model: str, kind: str, subs: list[str], workers: int = 2):
    """Stack subject maps: kind 'cope1'..'cope4' or 'subj-masks'. Returns (n, x, y, z), affine."""
    def one(s):
        if kind == "subj-masks":
            rel = f"{SUBJ}{model}/subj-masks/{s}_func-mask.nii.gz"
        else:
            rel = f"{SUBJ}{model}/{kind}/{s}_{kind}.nii.gz"
        im = read_nifti(rel)
        return np.asarray(im.dataobj, dtype=np.float32), im.affine
    with ThreadPoolExecutor(workers) as ex:
        out = list(ex.map(one, subs))
    affs = [a for _, a in out]
    assert all(np.allclose(a, affs[0]) for a in affs)
    return np.stack([d for d, _ in out]), affs[0]


def read_fsl_matrix(rel: str) -> np.ndarray:
    txt = read_text(rel).split("/Matrix")[1]
    return np.array([[float(v) for v in ln.split()] for ln in txt.strip().splitlines() if ln.strip()])


def claim_seed(claim_id: str) -> int:
    return zlib.crc32(f"{PAPER_KEY}/{claim_id}".encode())


def vox_to_mni(ijk, affine) -> np.ndarray:
    ijk = np.atleast_2d(np.asarray(ijk, float))
    return ijk @ affine[:3, :3].T + affine[:3, 3]


# ---------------------------------------------------------------- GLM and permutations

def t_one_sample(Y: np.ndarray, signs: np.ndarray | None = None) -> np.ndarray:
    """t of the mean (contrast [1] on a column of ones). Y is (n, V); signs is (k, n) or None."""
    n = Y.shape[0]
    ss = (Y.astype(np.float64) ** 2).sum(0)
    if signs is None:
        signs = np.ones((1, n))
    m = (signs @ Y) / n
    var = (ss[None, :] - n * m ** 2) / (n - 1)
    with np.errstate(divide="ignore", invalid="ignore"):
        t = m / np.sqrt(var / n)
    return np.nan_to_num(t, nan=0.0, posinf=0.0, neginf=0.0)


def t_two_group(Y: np.ndarray, g1: np.ndarray, Y2sum=None) -> np.ndarray:
    """Pooled-variance t of mean(group 1) - mean(group 2), the contrast [1 -1] on two group
    columns. g1 is a (k, n) 0/1 matrix of group-1 membership, one row per permutation."""
    g1 = np.atleast_2d(g1).astype(np.float64)
    n = Y.shape[0]
    n1 = g1.sum(1, keepdims=True)
    n2 = n - n1
    Ysq = Y.astype(np.float64) ** 2
    s1 = g1 @ Y
    s2 = Y.sum(0)[None, :] - s1
    q1 = g1 @ Ysq
    q2 = Ysq.sum(0)[None, :] - q1
    m1, m2 = s1 / n1, s2 / n2
    sp2 = (q1 - n1 * m1 ** 2 + q2 - n2 * m2 ** 2) / (n - 2)
    with np.errstate(divide="ignore", invalid="ignore"):
        t = (m1 - m2) / np.sqrt(sp2 * (1 / n1 + 1 / n2))
    return np.nan_to_num(t, nan=0.0, posinf=0.0, neginf=0.0)


S26 = np.ones((3, 3, 3), bool)


def cluster_masses(vol: np.ndarray, thresh: float, excess: bool = False):
    """Clusters of vol > thresh and their mass: the sum of the values, or with excess=True the
    sum of the values minus thresh (the alternative definition, checked against the deposited
    corrected-p maps in the notebooks)."""
    lab, k = ndimage.label(vol > thresh, structure=S26)
    if k == 0:
        return lab, np.zeros(0)
    w = vol - thresh if excess else vol
    return lab, np.bincount(lab.ravel(), weights=np.where(lab > 0, w, 0.0).ravel())[1:]


_STATE: dict = {}


def _stat_chunk(P):
    """t maps (k, V) for permutations P under the design held in _STATE."""
    st = _STATE
    if st["kind"] == "signflip":
        return t_one_sample(st["Y"], P)
    # Freedman-Lane: residuals of Y on the nuisance Z permuted, t of the interest column x
    # (Frisch-Waugh: x_r = x residualised on Z; Rz = Y residualised on Z).
    inv = np.argsort(P, axis=1)
    W = st["xr"][inv]                       # (k, n)
    num = W @ st["Rz"]                      # x_r' Rz[perm]
    ss = st["ssR"][None, :] - (num ** 2) / st["xrx"]
    for q in st["Q"]:                       # remove the part of permuted residuals in span(Z)
        ss = ss - (q[inv] @ st["Rz"]) ** 2
    var = ss / st["df"]
    with np.errstate(divide="ignore", invalid="ignore"):
        t = (num / st["xrx"]) / np.sqrt(var / st["xrx"])
    return np.nan_to_num(t, nan=0.0, posinf=0.0, neginf=0.0)


def _null_chunk(rows):
    st = _STATE
    P = st["P"][rows[0]:rows[1]]
    T = _stat_chunk(P)
    out = np.zeros((T.shape[0], len(st["signs"])))
    vol = np.zeros(int(np.prod(st["shape"])))
    for j, t in enumerate(T):
        for s, sg in enumerate(st["signs"]):
            ts = sg * t
            if st["tfce"]:
                sc = tfce_scores(ts, st["nbr"])
                out[j, s] = sc.max() if sc.size else 0.0
            else:
                out[j, s] = _max_cluster_mass(ts, st["nbr26"], st["thresh"], st.get("excess", False))
    return out


def setup_design(Y, mask, kind, x=None, Z=None):
    """Prepare a test. kind 'signflip': one-sample test of the mean (randomise -1 or a design
    of ones). kind 'fl': t of the column x with nuisance columns Z, permuting residuals of Z
    (Freedman-Lane, randomise's default for a design with nuisance; with Z the intercept it is
    the same as relabelling rows)."""
    st = {"kind": kind, "mask": mask, "shape": mask.shape,
          "idx": np.flatnonzero(mask.ravel()), "n": Y.shape[0]}
    if kind == "signflip":
        st["Y"] = Y
    else:
        Z = np.ones((Y.shape[0], 1)) if Z is None else np.asarray(Z, float)
        Qz, _ = np.linalg.qr(Z)
        Rz = Y - Qz @ (Qz.T @ Y)
        xr = np.asarray(x, float) - Qz @ (Qz.T @ np.asarray(x, float))
        st.update(Rz=Rz, xr=xr, xrx=float(xr @ xr), ssR=(Rz ** 2).sum(0), Q=list(Qz.T),
                  df=Y.shape[0] - Z.shape[1] - 1)
    return st


def observed_t(st) -> np.ndarray:
    global _STATE
    _STATE = st
    n = st["n"]
    P = np.ones((1, n)) if st["kind"] == "signflip" else np.arange(n)[None, :]
    t = _stat_chunk(P)[0]
    vol = np.zeros(int(np.prod(st["shape"])))
    vol[st["idx"]] = t
    return vol.reshape(st["shape"])


def permutation_null(st, seed, n_perm=5000, signs=(1.0,), thresh=3.1, tfce=False,
                     workers=4, chunk=50, excess=False):
    """Null distribution of the maximum cluster mass (or TFCE) for each sign of the contrast,
    from n_perm permutations drawn with `seed`, the first one the identity. excess=True uses
    the sum of t - thresh as the mass (alternative definition, for the check only)."""
    global _STATE
    rng = np.random.default_rng(seed)
    n = st["n"]
    if st["kind"] == "signflip":
        P = rng.choice([-1.0, 1.0], size=(n_perm, n))
        P[0] = 1.0
    else:
        P = np.stack([rng.permutation(n) for _ in range(n_perm)])
        P[0] = np.arange(n)
    st = dict(st, P=P, signs=list(signs), thresh=thresh, tfce=tfce, excess=excess)
    if tfce and "nbr" not in st:
        st["nbr"] = neighbours6(st["mask"])
    if not tfce and "nbr26" not in st:
        st["nbr26"] = neighbours(st["mask"], 26)
    _STATE = st
    ranges = [(s, min(s + chunk, n_perm)) for s in range(0, n_perm, chunk)]
    if workers > 1:
        import multiprocessing as mp
        with mp.get_context("fork").Pool(workers) as pool:
            parts = pool.map(_null_chunk, ranges)
    else:
        parts = [_null_chunk(r) for r in ranges]
    return np.concatenate(parts)


def corrected_p(tmap, mask, null, thresh=3.1, tfce=False, nbr=None):
    """Corrected p map for one sign: share of permutations whose maximum reaches the observed
    cluster mass (or the voxel's TFCE score)."""
    pmap = np.ones(tmap.shape)
    if tfce:
        idx = np.flatnonzero(mask.ravel())
        sc = tfce_scores(tmap.ravel()[idx], nbr if nbr is not None else neighbours6(mask))
        p = np.searchsorted(np.sort(null), sc - 1e-9, side="left")
        p = 1.0 - p / len(null)
        flat = np.ones(tmap.size)
        flat[idx] = p
        return flat.reshape(tmap.shape)
    lab, mass = cluster_masses(np.where(mask, tmap, 0.0), thresh)
    for k, m in enumerate(mass, start=1):
        pmap[lab == k] = (null >= m - 1e-9).mean()
    return pmap


def neighbours6(mask: np.ndarray) -> np.ndarray:
    return neighbours(mask, 6)


def neighbours(mask: np.ndarray, conn: int) -> np.ndarray:
    """For each mask voxel (in mask order), the mask indices of its 6 or 26 neighbours (-1: none)."""
    idx = -np.ones(mask.shape, np.int64)
    pos = np.argwhere(mask)
    idx[tuple(pos.T)] = np.arange(len(pos))
    if conn == 6:
        offs = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    else:
        offs = [(a, b, c) for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1) if (a, b, c) != (0, 0, 0)]
    out = -np.ones((len(pos), len(offs)), np.int64)
    for k, d in enumerate(offs):
        q = pos + np.array(d)
        ok = np.all((q >= 0) & (q < np.array(mask.shape)), axis=1)
        out[ok, k] = idx[tuple(q[ok].T)]
    return out


@njit(cache=True)
def _max_cluster_mass_core(t, nbr, thresh, sub):
    V = t.shape[0]
    parent = np.arange(V)
    mass = np.zeros(V)
    for v in range(V):
        if t[v] > thresh:
            for q in range(nbr.shape[1]):
                u = nbr[v, q]
                if u >= 0 and u < v and t[u] > thresh:
                    ru = _find(parent, u)
                    rv = _find(parent, v)
                    if ru != rv:
                        parent[rv] = ru
    best = 0.0
    for v in range(V):
        if t[v] > thresh:
            r = _find(parent, v)
            mass[r] += t[v] - sub
    for v in range(V):
        if mass[v] > best:
            best = mass[v]
    return best


def _max_cluster_mass(t, nbr26, thresh, excess=False):
    """Largest cluster mass (sum of t over 26-connected voxels with t > thresh; with excess=True
    the sum of t - thresh), in mask order."""
    return _max_cluster_mass_core(np.ascontiguousarray(t, dtype=np.float64), nbr26, float(thresh),
                                  float(thresh) if excess else 0.0)


@njit(cache=True)
def _find(parent, a):
    while parent[a] != a:
        parent[a] = parent[parent[a]]
        a = parent[a]
    return a


@njit(cache=True)
def _find_pot(parent, off, a, path):
    """Root of a, compressing the path while keeping each node's score, which is the sum of
    `off` from the node up to and including its root. `path` is a work buffer."""
    if parent[a] == a:
        return a
    if parent[parent[a]] == parent[a]:
        return parent[a]
    n = 0
    b = a
    while parent[b] != b:
        path[n] = b
        n += 1
        b = parent[b]
    r = b
    acc = 0.0
    for i in range(n - 1, -1, -1):
        v = path[i]
        if parent[v] != r:
            acc += off[v]
            off[v] = acc
            parent[v] = r
        else:
            acc = off[v]
    return r


@njit(cache=True)
def _tfce_core(t, order, nbr, H, E, nsteps):
    V = t.shape[0]
    score = np.zeros(V)
    if order.shape[0] == 0:
        return score
    tmax = t[order[0]]
    if tmax <= 0:
        return score
    dh = tmax / nsteps
    parent = np.arange(V)
    size = np.zeros(V, np.int64)
    off = np.zeros(V)
    added = np.zeros(V, np.bool_)
    isroot = np.zeros(V, np.bool_)
    roots = np.empty(order.shape[0], np.int64)
    path = np.empty(order.shape[0] + 1, np.int64)
    nroots = 0
    ptr = 0
    for k in range(nsteps, 0, -1):
        h = k * dh
        while ptr < order.shape[0] and t[order[ptr]] >= h:
            v = order[ptr]
            added[v] = True
            size[v] = 1
            isroot[v] = True
            roots[nroots] = v
            nroots += 1
            for q in range(nbr.shape[1]):
                u = nbr[v, q]
                if u >= 0 and added[u]:
                    ru = _find_pot(parent, off, u, path)
                    rv = _find_pot(parent, off, v, path)
                    if ru != rv:
                        if size[ru] < size[rv]:
                            ru, rv = rv, ru
                        parent[rv] = ru
                        off[rv] -= off[ru]
                        size[ru] += size[rv]
                        isroot[rv] = False
            ptr += 1
        w = h ** H * dh
        m = 0
        for i in range(nroots):
            r = roots[i]
            if isroot[r]:
                off[r] += size[r] ** E * w
                roots[m] = r
                m += 1
        nroots = m
    for i in range(ptr):
        v = order[i]
        r = _find_pot(parent, off, v, path)
        score[v] = off[v] + (off[r] if v != r else 0.0)
    return score


def tfce_scores(t: np.ndarray, nbr: np.ndarray, H=2.0, E=0.5, nsteps=100) -> np.ndarray:
    """FSL-style TFCE of the positive part of t (voxels in mask order)."""
    pos = np.flatnonzero(t > 0)
    order = pos[np.argsort(-t[pos], kind="stable")]
    return _tfce_core(t.astype(np.float64), order.astype(np.int64), nbr, H, E, nsteps)


# ---------------------------------------------------------------- cluster tables

def cluster_table(tmap: np.ndarray, pmap: np.ndarray, affine, alpha=0.05, nmax=6) -> pd.DataFrame:
    """Clusters of the significant voxels (p < alpha, the claims' criterion), as
    4d_get_randomise_output builds them."""
    sig = (pmap < alpha) & (tmap > 0)
    lab, k = ndimage.label(sig, structure=S26)
    rows = []
    mx = ndimage.maximum_filter(np.where(sig, tmap, -np.inf), footprint=S26, mode="constant",
                                cval=-np.inf)
    for c in range(1, k + 1):
        vox = lab == c
        tv = np.where(vox, tmap, -np.inf)
        peak = np.unravel_index(np.argmax(tv), tmap.shape)
        lm = np.argwhere(vox & (tmap >= mx))
        lm = lm[np.argsort(-tmap[tuple(lm.T)])][:nmax]
        rows.append({"size": int(vox.sum()), "max_t": float(tmap[peak]),
                     "peak_mni": tuple(np.round(vox_to_mni(peak, affine)[0]).astype(int)),
                     "p_corr": float(pmap[peak]),
                     "local_max_mni": [tuple(np.round(r).astype(int)) for r in vox_to_mni(lm, affine)],
                     "label": c})
    df = pd.DataFrame(rows)
    if len(df):
        df = df.sort_values("size", ascending=False).reset_index(drop=True)
    return df, lab


def match_reported(table: pd.DataFrame, lab: np.ndarray, affine, reported: list[dict],
                   radius=8.0) -> pd.DataFrame:
    """Detail C of the claims file: a reported cluster is found when (a) its peak lies inside a
    significant cluster or (b) a local maximum of a significant cluster lies within 8 mm."""
    inv = np.linalg.inv(affine)
    out = []
    for r in reported:
        rec = dict(r)
        rec["found_a"] = rec["found_b"] = False
        rec["match"] = None
        if r.get("mni") is not None:
            ijk = np.round(inv[:3, :3] @ np.array(r["mni"], float) + inv[:3, 3]).astype(int)
            inside = all(0 <= ijk[d] < lab.shape[d] for d in range(3))
            if inside and lab[tuple(ijk)] > 0:
                rec["found_a"] = True
                rec["match"] = int(table.index[table.label == lab[tuple(ijk)]][0])
            best = (np.inf, None)
            for i, row in table.iterrows():
                for lm in row.local_max_mni:
                    d = float(np.linalg.norm(np.array(lm) - np.array(r["mni"])))
                    if d < best[0]:
                        best = (d, i)
            rec["nearest_local_max_mm"] = round(best[0], 1)
            if best[0] <= radius:
                rec["found_b"] = True
                if rec["match"] is None:
                    rec["match"] = int(best[1])
        rec["found"] = rec["found_a"] or rec["found_b"]
        if rec["match"] is not None:
            m = table.loc[rec["match"]]
            rec["found_size"], rec["found_max_t"], rec["found_peak"] = int(m["size"]), round(float(m.max_t), 2), m.peak_mni
        out.append(rec)
    return pd.DataFrame(out)


def seeds_for(claim_id: str) -> list[int]:
    """The claim's seed and the four the registry asks for (seed + 1000 ... + 4000)."""
    s = claim_seed(claim_id)
    return [s + k for k in (0, 1000, 2000, 3000, 4000)]


def run_test(Y, mask, affine, kind, seeds, x=None, Z=None, signs=(1.0,), n_perm=5000,
             tfce=False, thresh=3.1):
    """Observed t map and, per seed and sign, the cluster table of corrected p < 0.05."""
    st = setup_design(Y, mask, kind, x=x, Z=Z)
    t = observed_t(st)
    nbr = neighbours6(mask) if tfce else None
    if tfce:
        st["nbr"] = nbr
    out = {}
    for seed in seeds:
        null = permutation_null(st, seed, n_perm=n_perm, signs=signs, thresh=thresh, tfce=tfce)
        for k, sg in enumerate(signs):
            ts = sg * t
            pm = corrected_p(ts, mask, null[:, k], thresh=thresh, tfce=tfce, nbr=nbr)
            tab, lab = cluster_table(ts, pm, affine)
            out[(seed, sg)] = {"table": tab, "lab": lab, "min_p": float(pm[mask].min()),
                               "max_t": float(ts[mask].max()), "null": null[:, k]}
    return t, out


def compare_deposited(t, mask, null, deposited_corrp, affine, null_excess=None, thresh=3.1,
                      min_size=10):
    """Per cluster of t > thresh (26-connected, at least min_size voxels): size, maximum t and
    its MNI coordinate, the corrected p here (sum of t; null from run_test), the corrected p
    with the mass as the sum of t - thresh (null_excess, when given), and the p of randomise's
    deposited map (output_clusterm_corrp_tstat*, which holds 1 - p; the largest value in the
    cluster). randomise drew its own permutations, so its p differs from these by Monte Carlo
    error, about 0.003 at p = 0.05 with 5000 permutations."""
    dep = np.asarray(read_nifti(deposited_corrp).dataobj, dtype=float)
    vol = np.where(mask, t, 0.0)
    lab, mass = cluster_masses(vol, thresh)
    _, mass_x = cluster_masses(vol, thresh, excess=True)
    rows = []
    for k in range(1, len(mass) + 1):
        vox = lab == k
        if vox.sum() < min_size:
            continue
        peak = np.unravel_index(np.argmax(np.where(vox, t, -np.inf)), t.shape)
        r = {"size": int(vox.sum()), "max_t": round(float(t[peak]), 2),
             "peak_mni": tuple(int(v) for v in np.round(vox_to_mni(peak, affine)[0])),
             "p_sum_t": float((null >= mass[k - 1] - 1e-9).mean())}
        if null_excess is not None:
            r["p_excess"] = float((null_excess >= mass_x[k - 1] - 1e-9).mean())
        r["p_deposited"] = round(1.0 - float(dep[vox].max()), 4)
        rows.append(r)
    return pd.DataFrame(rows).sort_values("size", ascending=False).reset_index(drop=True)


def rds_random_intercepts(rel: str) -> list[int]:
    """Participant IDs with a random intercept in a deposited brms fit (.rds): the stanfit's
    parameter names r_ID[<id>,Intercept], read from the decompressed R serialization (R's
    strings are stored as plain bytes). Python has no reader for a full brmsfit object."""
    import re
    raw = gzip.decompress(read_bytes(rel))
    return sorted({int(m) for m in re.findall(rb"r_ID\[(\d+),Intercept\]", raw)})


def summarize_seeds(res: dict, sign: float = 1.0) -> pd.DataFrame:
    rows = []
    for (seed, sg), r in res.items():
        if sg != sign:
            continue
        tab = r["table"]
        rows.append({"seed": seed, "n_clusters": len(tab), "min_corr_p": r["min_p"],
                     "max_t": round(r["max_t"], 3),
                     "sizes": list(tab["size"]) if len(tab) else []})
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- naturalness ratings

RATINGS_CSV = "Data/behavioral/obs_rating_preprocessed.csv"


def fit_ratings(df: pd.DataFrame, seed: int, warmup=1500, iter_=6000, chains=4) -> pd.DataFrame:
    """Cumulative-probit mixed model of 4_brms_analysis.R, refitted with NumPyro NUTS.

    resp ~ 1 + group + sync_cent + group:sync_cent + mq_cent + (1 | ID); missed responses
    (resp == 0) removed; group sum-coded with R's level order (ASD = +1, TD = -1, so `group1`
    is the autistic level); priors normal(-0.67, 1), normal(0, 1), normal(0.67, 1) on the three
    thresholds, normal(0, 1) on the coefficients, half-normal(0, 1) on the random-intercept SD
    (brms bounds an sd prior at zero); 4 chains, 6000 iterations with 1500 warm-up. All from
    the script and the claim's criterion. As in brms, the threshold priors apply to the
    thresholds of the model with centred predictors (brms centres the design matrix); the
    coefficients are not affected. Ordered thresholds are enforced. brms initialises within
    +-0.1 (init = 0.1); here within +-0.2 on the unconstrained scale (init_to_uniform), a
    standard choice that does not change the posterior. Returns posterior draws of the four
    coefficients."""
    import os
    if "jax" not in __import__("sys").modules:
        os.environ["XLA_FLAGS"] = f"--xla_force_host_platform_device_count={chains}"
    import jax
    import jax.numpy as jnp
    import numpyro
    import numpyro.distributions as dist
    from jax.scipy.stats import norm
    from numpyro.infer import MCMC, NUTS, init_to_uniform

    d = df[df.resp != 0]
    ids = pd.Categorical(d.ID)
    sid = jnp.asarray(ids.codes)
    n_s = len(ids.categories)
    g = np.where(d.group.values == "ASD", 1.0, -1.0)
    X = np.column_stack([g, d.sync_cent.values, g * d.sync_cent.values, d.mq_cent.values])
    Xc = jnp.asarray(X - X.mean(0))
    y = jnp.asarray(d.resp.values - 1)

    def model(Xc, sid, y):
        b = numpyro.sample("b", dist.Normal(0, 1).expand([4]))
        tau = numpyro.sample("tau", dist.Normal(jnp.array([-0.67, 0.0, 0.67]), 1.0))
        sd = numpyro.sample("sd", dist.HalfNormal(1.0))
        z = numpyro.sample("z", dist.Normal(0, 1).expand([n_s]))
        eta = Xc @ b + sd * z[sid]
        cdf = norm.cdf(tau[None, :] - eta[:, None])
        n = eta.shape[0]
        cdf = jnp.concatenate([jnp.zeros((n, 1)), cdf, jnp.ones((n, 1))], 1)
        p = jnp.clip(jnp.diff(cdf, axis=1), 1e-12, 1.0)
        numpyro.factor("ordered", jnp.where(jnp.all(jnp.diff(tau) > 0), 0.0, -jnp.inf))
        numpyro.sample("y", dist.Categorical(probs=p), obs=y)

    mcmc = MCMC(NUTS(model, init_strategy=init_to_uniform(radius=0.2)), num_warmup=warmup,
                num_samples=iter_ - warmup, num_chains=chains, progress_bar=False,
                chain_method="parallel" if jax.local_device_count() >= chains else "sequential")
    mcmc.run(jax.random.PRNGKey(seed), Xc, sid, y)
    b = np.asarray(mcmc.get_samples()["b"])
    extra = mcmc.get_extra_fields()
    div = int(np.asarray(extra["diverging"]).sum()) if "diverging" in extra else -1
    from numpyro.diagnostics import split_gelman_rubin
    rhat = np.asarray(split_gelman_rubin(np.asarray(mcmc.get_samples(group_by_chain=True)["b"])))
    out = pd.DataFrame(b, columns=["group1", "sync_cent", "group1:sync_cent", "mq_cent"])
    out.attrs.update(divergences=div, rhat=rhat.tolist(), n_obs=int(len(d)), n_subjects=n_s)
    return out
