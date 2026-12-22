"""Docking of PAI to the active human M2 receptor, after SI 5.1 of Riefolo et al. (2019).

From SI 5.1: PDB 4MQT chain A without ligands, ions and water; new side-chain rotamers for Tyr-104,
Tyr-403 and Tyr-426 and nothing else moved; a rigid receptor; every rotatable bond of the ligand
free; the grid box below; exhaustiveness 8, other settings at their defaults; three runs per isomer
and the best pose of each.

What differs or is chosen here:
- The rotamers are not given in the paper. Every combination of the common tyrosine rotamers of the
  penultimate rotamer library (Lovell et al. 2000: p90, t80, m-85, m-30) and of the crystal
  conformation is built, and those with all three side chains turned and without a clash are docked
  (`receptor_models`). It is one of the libraries UCSF Chimera offers (its Rotamers documentation lists it
  as "Richardson (common-atom)"); SI 5.1 names Chimera and not the library.
- AutoDock Vina 1.2 replaces the Vina in PyRx 0.8, with the same (`vina`) scoring function.
- Hydrogens come from PDBFixer (receptor) and RDKit (ligand), and the ligand geometry from RDKit's
  MMFF94 in place of Chem3D's MM2. The Vina score uses no charges, so none are assigned.
- Iperoxo is docked back as a positive control (`redock`), which the paper does not report.
- A pose is assigned to the orthosteric site by distance (`site_of`), as the paper judged it by eye.
"""

from __future__ import annotations

import io
import itertools
import os
import random
import tempfile

import fsspec
import numpy as np
from meeko import MoleculePreparation, PDBQTWriterLegacy
from openmm import Platform
from openmm.app import PDBFile
from pdbfixer import PDBFixer
from rdkit import Chem
from rdkit.Chem import AllChem
from scipy.spatial import cKDTree
from vina import Vina

PDB_URL = "https://files.rcsb.org/download/4MQT.pdb"
CENTER, SIZE = [-2.98, -11.92, -12.00], [10.08, 27.44, 28.96]   # SI 5.1
EXHAUSTIVENESS = 8                                              # SI 5.1
LID = ("104", "403", "426")                                     # SI 5.1
ROTAMERS = {"p90": (62, 90), "t80": (-177, 80), "m-85": (-65, -85), "m-30": (-65, -30)}
CLASH = 2.3      # heavy atoms closer than this (Angstrom) clash. Lenient: at 2.6 no library rotamer fits (see the notebook)
SMILES = {iso: f"O=C1c2ccccc2C(=O)N1CCC[N+](C)(C)Cc1ccc(/N=N{b}c2ccc(C[N+](C)(C)CC#CCOC3=NOCC3)cc2)cc1"
          for iso, b in (("trans", "/"), ("cis", "\\"))}
IPX_SMILES = "C[N+](C)(C)CC#CCOC1=NOCC1"
IPX_PART = Chem.MolFromSmarts("[N+](C)(C)CC#CCOC1=NOCC1")   # the iperoxo moiety, from its ammonium to its isoxazoline
IPX_METHYLS = Chem.MolFromSmarts("[N+]([CX4H3])([CX4H3])CC#CCOC1=NOCC1")   # the same with the two methyls, where IPX_PART can take the benzyl carbon for one
PHT = Chem.MolFromSmarts("O=C1c2ccccc2C(=O)N1")


def pdb_text() -> str:
    with fsspec.open(PDB_URL, "rt") as f:
        return f.read()


def iperoxo(text: str) -> np.ndarray:
    """Heavy atoms of the iperoxo of the crystal structure (residue IXO of chain A)."""
    return np.array([[float(x[30:38]), float(x[38:46]), float(x[46:54])] for x in text.splitlines()
                     if x.startswith("HETATM") and x[17:20] == "IXO" and x[21] == "A"])


def receptor_atoms(text: str, placement: int | None = 1) -> list:
    """Chain A with missing side-chain atoms and hydrogens added: residue number, residue, atom, element, xyz.

    `placement` seeds where the added atoms go. PAI is docked with placement 1 only, a choice of this attempt; the
    control `redock` is also run with others. None leaves it unseeded, as PDBFixer does by default."""
    chain = "\n".join(x for x in text.splitlines() if x.startswith("ATOM") and x[21] == "A" and x[16] in " A")
    # The Reference platform and a seeded `random` make the hydrogens the same on every call: OpenMM starts them at
    # random positions and minimises, and a change in their coordinates changes the result of a Vina seed.
    fixer = PDBFixer(pdbfile=io.StringIO(chain + "\nEND\n"), platform=Platform.getPlatformByName("Reference"))
    fixer.missingResidues = {}          # the gap of the third intracellular loop is left open
    fixer.findNonstandardResidues()
    fixer.findMissingAtoms()
    fixer.addMissingAtoms(seed=placement)
    random.seed(placement)
    fixer.addMissingHydrogens(7.4)
    out = io.StringIO()
    PDBFile.writeFile(fixer.topology, fixer.positions, out, keepIds=True)
    atoms = []
    for x in out.getvalue().splitlines():
        if x.startswith("ATOM") or x.startswith("HETATM"):
            atoms.append([x[22:26].strip(), x[17:20], x[12:16].strip(), x[76:78].strip(),
                          np.array([float(x[30:38]), float(x[38:46]), float(x[46:54])])])
    return atoms


def dihedral(p):
    b0, b1, b2 = p[0] - p[1], p[2] - p[1], p[3] - p[2]
    b1 = b1 / np.linalg.norm(b1)
    v, w = b0 - (b0 @ b1) * b1, b2 - (b2 @ b1) * b1
    return np.degrees(np.arctan2(np.cross(b1, v) @ w, v @ w))


def turn(x, a, b, degrees):
    """Rotate points x about the axis from a to b."""
    k = (b - a) / np.linalg.norm(b - a)
    t = np.radians(degrees)
    v = x - a
    return a + v * np.cos(t) + np.cross(k, v) * np.sin(t) + np.outer(v @ k, k) * (1 - np.cos(t))


def set_rotamer(names, xyz, chi1, chi2):
    """The atoms of one tyrosine with its side chain turned to chi1 and chi2 (degrees)."""
    at = {n: i for i, n in enumerate(names)}
    xyz = xyz.copy()
    back = {"N", "CA", "C", "O", "H", "HA", "CB"}
    for quad, target, fixed in ((("N", "CA", "CB", "CG"), chi1, back), (("CA", "CB", "CG", "CD1"), chi2, back | {"HB2", "HB3", "CG"})):
        move = [i for n, i in at.items() if n not in fixed]
        now = dihedral([xyz[at[n]] for n in quad])
        xyz[move] = turn(xyz[move], xyz[at[quad[1]]], xyz[at[quad[2]]], target - now)
    return xyz


def receptor_models(atoms) -> list:
    """Every combination of rotamers at the three tyrosines, with the closest heavy-atom contact of the turned
    side chains to the rest of the protein and to each other."""
    xyz = np.array([a[4] for a in atoms])
    heavy = np.array([a[3] != "H" for a in atoms])
    where = {n: np.array([i for i, a in enumerate(atoms) if a[0] == n]) for n in LID}
    side = {n: np.array([i for i in where[n] if atoms[i][2] in ("CG", "CD1", "CD2", "CE1", "CE2", "CZ", "OH")]) for n in LID}
    lid = np.concatenate([where[n] for n in LID])
    rest = np.array([i for i in np.flatnonzero(heavy) if i not in set(lid)])
    tree = cKDTree(xyz[rest])
    options = {}
    for n in LID:
        names = [atoms[i][2] for i in where[n]]
        options[n] = [("crystal", xyz[where[n]])] + [(k, set_rotamer(names, xyz[where[n]], *v)) for k, v in ROTAMERS.items()]
    models = []
    for combo in itertools.product(*(options[n] for n in LID)):
        new = xyz.copy()
        for n, (_, x) in zip(LID, combo):
            new[where[n]] = x
        turned = [n for n, (k, _) in zip(LID, combo) if k != "crystal"]
        d = [np.inf]
        for n in turned:
            d.append(tree.query(new[side[n]])[0].min())
            others = np.concatenate([[i for i in where[m] if heavy[i]] for m in LID if m != n])
            d.append(cKDTree(new[others]).query(new[side[n]])[0].min())
        models.append({"rotamers": tuple(k for k, _ in combo), "closest": float(min(d)), "xyz": new})
    return models


AROMATIC = {"PHE": {"CG", "CD1", "CD2", "CE1", "CE2", "CZ"}, "TYR": {"CG", "CD1", "CD2", "CE1", "CE2", "CZ"},
            "TRP": {"CG", "CD1", "CD2", "CE2", "CE3", "CZ2", "CZ3", "CH2"}, "HIS": {"CG", "CD2", "CE1"}}


def receptor_pdbqt(atoms, xyz) -> str:
    """AutoDock atom types, with polar hydrogens only. Charges are written as 0, which the Vina score does not use."""
    heavy = np.array([a[3] != "H" for a in atoms])
    tree = cKDTree(xyz[heavy])
    index = np.flatnonzero(heavy)
    parent = {i: index[tree.query(xyz[i])[1]] for i in np.flatnonzero(~heavy)}
    has_h = {j for j in parent.values()}
    lines = []
    for i, (num, res, name, el, _) in enumerate(atoms):
        if el == "H":
            if atoms[parent[i]][3] not in "NOS":
                continue
            kind = "HD"
        elif el == "C":
            kind = "A" if name in AROMATIC.get(res, ()) else "C"
        elif el == "N":
            kind = "NA" if res == "HIS" and name in ("ND1", "NE2") and i not in has_h else "N"
        else:
            kind = {"O": "OA", "S": "SA"}[el]
        lines.append(f"ATOM  {len(lines) + 1:5d} {name:<4s} {res} A{int(num):4d}    {xyz[i][0]:8.3f}{xyz[i][1]:8.3f}{xyz[i][2]:8.3f}"
                     f"  1.00  0.00     0.000 {kind:<2s}")
    return "\n".join(lines) + "\n"


def pdbqt(mol) -> str:
    text, ok, message = PDBQTWriterLegacy.write_string(MoleculePreparation().prepare(mol)[0])
    if not ok:
        raise RuntimeError(message)
    return text


def iperoxo_ligand():
    """Iperoxo built from its SMILES, for docking it back as a positive control."""
    mol = Chem.AddHs(Chem.MolFromSmiles(IPX_SMILES))
    AllChem.EmbedMolecule(mol, randomSeed=1)
    AllChem.MMFFOptimizeMolecule(mol, maxIters=20000)
    return mol, pdbqt(mol)


def iperoxo_crystal(text: str):
    """The iperoxo of the crystal structure as a molecule with its bond orders."""
    lines = [x for x in text.splitlines() if x.startswith("HETATM") and x[17:20] == "IXO" and x[21] == "A"]
    return AllChem.AssignBondOrdersFromTemplate(Chem.MolFromSmiles(IPX_SMILES), Chem.MolFromPDBBlock("\n".join(lines) + "\nEND\n"))


def rmsd(mol, xyz, crystal) -> float:
    """Heavy-atom RMSD to the crystal's iperoxo without moving the pose, over the symmetry-equivalent matches."""
    ref = crystal.GetConformer().GetPositions()
    return min(float(np.sqrt(((xyz[list(m)] - ref) ** 2).sum(1).mean())) for m in mol.GetSubstructMatches(crystal, uniquify=False))


def ligand(isomer: str):
    """The molecule in RDKit and its PDBQT."""
    mol = Chem.AddHs(Chem.MolFromSmiles(SMILES[isomer]))
    AllChem.EmbedMolecule(mol, randomSeed=1)       # a start geometry: Vina samples every torsion again
    # MMFF94 turns the cis azo group to trans when it is free, so its dihedral is held: 180 degrees in
    # trans, and within 10 of planar in cis, near its value in cis-azobenzene.
    props = AllChem.MMFFGetMoleculeProperties(mol)
    field = AllChem.MMFFGetMoleculeForceField(mol, props)
    low, high = (-10, 10) if isomer == "cis" else (170, 190)
    field.MMFFAddTorsionConstraint(*mol.GetSubstructMatch(Chem.MolFromSmarts("cN=Nc")), False, low, high, 1000.0)
    field.Minimize(maxIts=20000)
    return mol, pdbqt(mol)


def azo_dihedral(mol) -> float:
    m = mol.GetSubstructMatch(Chem.MolFromSmarts("cN=Nc"))
    return abs(dihedral(mol.GetConformer().GetPositions()[list(m)]))


def pose_xyz(pose: str, ligand_text: str, mol) -> np.ndarray:
    """Heavy-atom coordinates of the first pose in the atom order of `mol`; hydrogens are NaN.

    Meeko's index map (REMARK SMILES IDX) numbers the atoms of the SMILES that Meeko writes beside it, which
    has its own atom order. That SMILES is matched to `mol` to bring the coordinates back. Atoms that are
    equivalent by symmetry may be exchanged, which does not move the centre of a group."""
    pairs, smiles = [], None
    for x in ligand_text.splitlines():
        if x.startswith("REMARK SMILES IDX"):
            v = [int(k) for k in x.split()[3:]]
            pairs += list(zip(v[::2], v[1::2]))
        elif x.startswith("REMARK SMILES "):
            smiles = x.split()[2]
    order = mol.GetSubstructMatch(Chem.MolFromSmiles(smiles))
    if len(order) != mol.GetNumHeavyAtoms():
        raise ValueError("the SMILES in the PDBQT does not match the ligand")
    at = {int(x[6:11]): [float(x[30:38]), float(x[38:46]), float(x[46:54])] for x in pose.split("ENDMDL")[0].splitlines()
          if x.startswith(("ATOM", "HETATM"))}
    out = np.full((mol.GetNumAtoms(), 3), np.nan)
    for smiles_index, serial in pairs:
        out[order[smiles_index - 1]] = at[serial]
    return out


def docker(receptor_text: str, cpu: int, seed: int) -> Vina:
    v = Vina(sf_name="vina", cpu=cpu, seed=seed, verbosity=0)
    with tempfile.NamedTemporaryFile("w", suffix=".pdbqt", delete=False) as f:   # Vina reads a receptor from a file only
        f.write(receptor_text)
    try:
        v.set_receptor(f.name)
    finally:
        os.unlink(f.name)
    v.compute_vina_maps(center=CENTER, box_size=SIZE)
    return v


def site_of(mol, xyz, ipx) -> dict:
    """Distance of the centres of the iperoxo moiety (from its ammonium to its isoxazoline) and of the
    phthalimide to the centre of the crystal's iperoxo. The part in the orthosteric site is the one within 4
    Angstrom of it, about half the length of iperoxo (an assumption)."""
    match = mol.GetSubstructMatch(IPX_PART)
    d_ipx = float(np.linalg.norm(xyz[list(match)].mean(0) - ipx.mean(0)))
    d_pht = float(np.linalg.norm(xyz[list(mol.GetSubstructMatch(PHT))].mean(0) - ipx.mean(0)))
    part = "iperoxo" if d_ipx <= min(4, d_pht) else "phthalimide" if d_pht <= 4 else "neither"
    return {"iperoxo_dist": d_ipx, "phthalimide_dist": d_pht, "orthosteric": part}


def dock(job) -> dict:
    """One Vina run: receptor text, ligand, seed. Returns the best pose's affinity and place."""
    name, receptor_text, isomer, mol, ligand_text, seed, ipx, exhaustiveness = job
    v = docker(receptor_text, 1, seed)
    v.set_ligand_from_string(ligand_text)
    v.dock(exhaustiveness=exhaustiveness, n_poses=9)
    if len(v.energies(n_poses=1)) == 0:
        return {"model": name, "isomer": isomer, "seed": seed, "affinity": np.nan}
    xyz = pose_xyz(v.poses(n_poses=1), ligand_text, mol)
    return {"model": name, "isomer": isomer, "seed": seed, "affinity": float(v.energies(n_poses=1)[0][0]), **site_of(mol, xyz, ipx),
            "pose": v.poses(n_poses=1)}


def redock(job) -> dict:
    """One Vina run of iperoxo itself: its best pose's affinity and RMSD to the crystal's iperoxo."""
    name, receptor_text, mol, ligand_text, seed, crystal, exhaustiveness = job
    v = docker(receptor_text, 1, seed)
    v.set_ligand_from_string(ligand_text)
    v.dock(exhaustiveness=exhaustiveness, n_poses=9)
    xyz = pose_xyz(v.poses(n_poses=1), ligand_text, mol)
    return {"model": name, "seed": seed, "affinity": float(v.energies(n_poses=1)[0][0]), "RMSD": rmsd(mol, xyz, crystal)}
