"""The four control RDMs of Supplement D of Taylor et al. (2025).

Letter frequency: SUBTLEX-DE raw counts (Brysbaert et al. 2011), from the copy in the first author's public repository
github.com/JackEdTaylor/orthoPE at a fixed commit. Lower-case letters only, each occurrence weighted by the word's count.

Assumption, phonemes: the paper's epitran mapping files and letter-name transcriptions are in the GIN repository that
refused access in the first two author runs; the fourth notebook uses the authors' RDMs when the server answers (authors_repo.py). The transcriptions below are standard German ones. While preparing, each was compared with the 24 PanPhon
features per letter drawn in Supplementary Figure 8, and where German allows more than one the one nearest to the figure was taken
(for example schwa for e, z for s, the vocalised r). The features come from the PanPhon library, as in the paper.
"""
import io

import numpy as np
import pandas as pd
import requests

ORTHOPE = "75392ebb40e1e913c4de0cee7616dbc1a353a5ad"
LETTERS = list("abcdefghijklmnopqrstuvwxyzäöüß")
I, J = np.array([(i, j) for i in range(30) for j in range(i)]).T
DOMINANT = "a b k d ə f ɡ h i j k l m n oː p k ɐ z t uː f v ks y t͡s e ø y s".split()
NAMES = ("aː beː t͡seː deː eː ɛf ɡeː haː iː jɔt kaː ɛl ɛm ɛn oː peː kuː ɛʁ ɛs teː uː fau veː iks ypsilɔn t͡sɛt "
         "ɛː øː yː ɛst͡sɛt").split()


def letter_frequency():
    u = f"https://raw.githubusercontent.com/JackEdTaylor/orthoPE/{ORTHOPE}/data_repository/corpora/SUBTLEX-DE.tsv"
    r = requests.get(u, timeout=120)
    r.raise_for_status()
    d = pd.read_csv(io.BytesIO(r.content), sep="\t", keep_default_na=False)
    n = d.raw_freq.astype(float)
    return np.array([(d.word.str.count(c) * n).sum() for c in LETTERS])


def features(words):
    import panphon
    ft = panphon.FeatureTable()
    out = []
    for w in words:
        v = np.array(ft.word_to_vector_list(w, numeric=True), float)
        assert len(v), w
        out.append(v.mean(0))
    return np.array(out)


def control_rdms(size):
    f = letter_frequency()
    corr = lambda x: (1 - np.corrcoef(x))[I, J]
    return {"size": np.abs(size[I] - size[J]), "frequency": np.abs(f[I] - f[J]),
            "phoneme": corr(features(DOMINANT)), "name": corr(features(NAMES))}, f
