"""A minimal reader of R's serialization format (XDR, versions 2 and 3), for the workspace of
OSF:qr6ne (Analysis/ARED_analysis_kids_dogs_pigs_MODELS_OSF.RData).

The workspace holds byte-compiled closures, environments and lme4 fits (S4 objects) besides
data frames, which general Python readers of .RData files do not accept. This reader follows
R's own reader (src/main/serialize.c, ReadItem, ReadBC and ReadBCLang) and parses every item,
byte code included, into plain Python objects:

- atomic vectors become `RVector(type, values, attributes)`; character strings are `str`, NA is
  `None`;
- pairlists, calls and closures become `RList(type, items, attributes)` with (tag, value)
  items; environments become `REnv(frame, attributes)`, with the frame as a dict; S4 objects
  `RS4(attributes)`;
- references (to symbols, environments) are resolved to the same Python object.

`load_workspace(data)` returns the workspace's objects as a dict, name to value, in the order
they are stored. `to_frame(obj)` turns an R data frame into a pandas DataFrame (factors become
their labels). Nothing here can change a result: it reads what the workspace holds.
"""

from __future__ import annotations

import gzip
import struct
from dataclasses import dataclass, field

import numpy as np
import pandas as pd

NILSXP, SYMSXP, LISTSXP, CLOSXP, ENVSXP, PROMSXP, LANGSXP = 0, 1, 2, 3, 4, 5, 6
SPECIALSXP, BUILTINSXP, CHARSXP, LGLSXP, INTSXP, REALSXP, CPLXSXP = 7, 8, 9, 10, 13, 14, 15
STRSXP, DOTSXP, VECSXP, EXPRSXP, BCODESXP, EXTPTRSXP, WEAKREFSXP = 16, 17, 19, 20, 21, 22, 23
RAWSXP, S4SXP = 24, 25
REFSXP, NILVALUE_SXP, GLOBALENV_SXP, UNBOUNDVALUE_SXP, MISSINGARG_SXP = 255, 254, 253, 252, 251
BASENAMESPACE_SXP, NAMESPACESXP, PACKAGESXP, PERSISTSXP = 250, 249, 248, 247
CLASSREFSXP, GENERICREFSXP, BCREPDEF, EMPTYENV_SXP, BASEENV_SXP = 246, 245, 244, 242, 241
ATTRLANGSXP, ATTRLISTSXP, ALTREP_SXP, BCREPREF = 240, 239, 238, 243

NA_INT = -2147483648


@dataclass
class RVector:
    type: int
    values: object
    attributes: dict = field(default_factory=dict)


@dataclass
class RList:
    type: int
    items: list            # (tag or None, value)
    attributes: dict = field(default_factory=dict)


@dataclass
class REnv:
    frame: dict = field(default_factory=dict)
    attributes: dict = field(default_factory=dict)


@dataclass
class RS4:
    attributes: dict = field(default_factory=dict)


@dataclass
class RSymbol:
    name: str


class _Special:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"<{self.name}>"


NULL = None
GLOBALENV = _Special("R_GlobalEnv")
EMPTYENV = _Special("R_EmptyEnv")
BASEENV = _Special("R_BaseEnv")
BASENAMESPACE = _Special("base namespace")
UNBOUND = _Special("unbound")
MISSINGARG = _Special("missing arg")


def _attrs(pl):
    if not isinstance(pl, RList):
        return {}
    return {(t.name if isinstance(t, RSymbol) else str(t)): v for t, v in pl.items}


class _Reader:
    def __init__(self, buf):
        self.b = buf
        self.p = 0
        self.refs = []

    def int(self):
        v = struct.unpack_from(">i", self.b, self.p)[0]
        self.p += 4
        return v

    def length(self):
        n = self.int()
        if n == -1:
            hi, lo = self.int(), self.int()
            n = (hi << 32) + lo
        return n

    def ints(self, n):
        v = np.frombuffer(self.b, ">i4", n, self.p).astype(np.int64)
        self.p += 4 * n
        return v

    def doubles(self, n):
        v = np.frombuffer(self.b, ">f8", n, self.p).astype(float)
        self.p += 8 * n
        return v

    def string(self, n):
        s = bytes(self.b[self.p:self.p + n])
        self.p += n
        return s.decode("utf-8", errors="replace")

    def persistent_names(self):
        if self.int() != 0:
            raise ValueError("bad persistent string vector")
        n = self.int()
        return [self.item() for _ in range(n)]

    def item(self):
        flags = self.int()
        t = flags & 0xFF
        has_attr = bool(flags & (1 << 9))
        has_tag = bool(flags & (1 << 10))
        if t == NILVALUE_SXP:
            return NULL
        if t == EMPTYENV_SXP:
            return EMPTYENV
        if t == BASEENV_SXP:
            return BASEENV
        if t == GLOBALENV_SXP:
            return GLOBALENV
        if t == UNBOUNDVALUE_SXP:
            return UNBOUND
        if t == MISSINGARG_SXP:
            return MISSINGARG
        if t == BASENAMESPACE_SXP:
            return BASENAMESPACE
        if t == REFSXP:
            i = flags >> 8
            if i == 0:
                i = self.int()
            return self.refs[i - 1]
        if t in (PERSISTSXP, NAMESPACESXP, PACKAGESXP):
            v = REnv(attributes={"(" + {PERSISTSXP: "persist", NAMESPACESXP: "namespace",
                                         PACKAGESXP: "package"}[t] + ")": self.persistent_names()})
            self.refs.append(v)
            return v
        if t == SYMSXP:
            v = RSymbol(self.item())
            self.refs.append(v)
            return v
        if t == ENVSXP:
            self.int()  # locked
            env = REnv()
            self.refs.append(env)
            enclos = self.item()
            frame = self.item()
            hashtab = self.item()
            env.attributes = _attrs(self.item())
            env.attributes["(enclos)"] = enclos
            if isinstance(frame, RList):
                for tg, v in frame.items:
                    env.frame[tg.name if isinstance(tg, RSymbol) else str(tg)] = v
            if isinstance(hashtab, RVector) and isinstance(hashtab.values, list):
                for chain in hashtab.values:
                    if isinstance(chain, RList):
                        for tg, v in chain.items:
                            env.frame[tg.name if isinstance(tg, RSymbol) else str(tg)] = v
            return env
        if t in (LISTSXP, LANGSXP, CLOSXP, PROMSXP, DOTSXP, ATTRLANGSXP, ATTRLISTSXP):
            items, attrs = [], {}
            first = True
            while True:
                a = _attrs(self.item()) if has_attr else {}
                if first:
                    attrs = a
                tag = self.item() if has_tag else None
                car = self.item()
                items.append((tag, car))
                first = False
                # the cdr: a further cell of the same chain, or its end
                flags = self.int()
                t2 = flags & 0xFF
                if t2 in (LISTSXP, LANGSXP, CLOSXP, PROMSXP, DOTSXP, ATTRLANGSXP, ATTRLISTSXP):
                    has_attr = bool(flags & (1 << 9))
                    has_tag = bool(flags & (1 << 10))
                    continue
                self.p -= 4
                rest = self.item()
                if rest is not NULL:
                    items.append(("(cdr)", rest))
                break
            return RList(t, items, attrs)
        if t == EXTPTRSXP:
            v = RVector(t, None)
            self.refs.append(v)
            self.item()
            self.item()
            v.attributes = _attrs(self.item()) if has_attr else {}
            return v
        if t == WEAKREFSXP:
            v = RVector(t, None)
            self.refs.append(v)
            v.attributes = _attrs(self.item()) if has_attr else {}
            return v
        if t in (SPECIALSXP, BUILTINSXP):
            return RVector(t, self.string(self.int()))
        if t == CHARSXP:
            n = self.int()
            return None if n == -1 else self.string(n)
        if t in (LGLSXP, INTSXP):
            v = self.ints(self.length())
        elif t == REALSXP:
            v = self.doubles(self.length())
        elif t == CPLXSXP:
            d = self.doubles(2 * self.length())
            v = d[0::2] + 1j * d[1::2]
        elif t == RAWSXP:
            n = self.length()
            v = bytes(self.b[self.p:self.p + n])
            self.p += n
        elif t == STRSXP:
            v = [self.item() for _ in range(self.length())]
        elif t in (VECSXP, EXPRSXP):
            v = [self.item() for _ in range(self.length())]
        elif t == BCODESXP:
            reps = [None] * self.int()
            v = self.bc1(reps)
        elif t == S4SXP:
            v = None
        elif t == ALTREP_SXP:
            info = self.item()
            state = self.item()
            attr = self.item()
            return _altrep(info, state, attr)
        else:
            raise ValueError(f"unsupported SEXP type {t} at byte {self.p}")
        attrs = _attrs(self.item()) if has_attr else {}
        if t == S4SXP:
            return RS4(attrs)
        return RVector(t, v, attrs)

    def bc1(self, reps):
        code = self.item()
        consts = []
        for _ in range(self.int()):
            t = self.int()
            if t == BCODESXP:
                consts.append(self.bc1(reps))
            elif t in (LANGSXP, LISTSXP, BCREPDEF, BCREPREF, ATTRLANGSXP, ATTRLISTSXP):
                consts.append(self.bclang(t, reps))
            else:
                consts.append(self.item())
        return ("bytecode", code, consts)

    def bclang(self, t, reps):
        if t == BCREPREF:
            return reps[self.int()]
        if t in (BCREPDEF, LANGSXP, LISTSXP, ATTRLANGSXP, ATTRLISTSXP):
            pos = -1
            if t == BCREPDEF:
                pos = self.int()
                t = self.int()
            cell = RList(t, [])
            if pos >= 0:
                reps[pos] = cell
            if t in (ATTRLANGSXP, ATTRLISTSXP):
                cell.attributes = _attrs(self.item())
            tag = self.item()
            car = self.bclang(self.int(), reps)
            cdr = self.bclang(self.int(), reps)
            cell.items = [(tag, car), ("(cdr)", cdr)]
            return cell
        return self.item()


def _altrep(info, state, attr):
    """The ALTREP classes R writes in a workspace: compact sequences and wrappers."""
    cls = info.items[0][1].name if isinstance(info, RList) else ""
    attrs = _attrs(attr)
    if cls == "compact_intseq":
        n, start, step = state.values
        return RVector(INTSXP, (start + step * np.arange(int(n))).astype(np.int64), attrs)
    if cls == "compact_realseq":
        n, start, step = state.values
        return RVector(REALSXP, start + step * np.arange(int(n)), attrs)
    if cls.startswith("wrap_"):
        inner = state.items[0][1] if isinstance(state, RList) else state
        if isinstance(inner, RVector):
            inner.attributes = {**inner.attributes, **attrs}
        return inner
    if cls == "deferred_string":
        arg = state.items[0][1] if isinstance(state, RList) else state
        vals = [None if (x == NA_INT) else str(x) for x in np.asarray(arg.values)]
        return RVector(STRSXP, vals, attrs)
    return RVector(-1, (cls, state), attrs)


def load_workspace(data: bytes) -> dict:
    """The objects of a .RData file (gzip, bzip2 or xz compressed, or not), name to value."""
    if data[:2] == b"\x1f\x8b":
        data = gzip.decompress(data)
    elif data[:3] == b"BZh":
        import bz2
        data = bz2.decompress(data)
    elif data[:6] == b"\xfd7zXZ\x00":
        import lzma
        data = lzma.decompress(data)
    if data[:5] not in (b"RDX2\n", b"RDX3\n"):
        raise ValueError("not an R workspace")
    r = _Reader(memoryview(data))
    r.p = 5
    if bytes(r.b[r.p:r.p + 2]) != b"X\n":
        raise ValueError("only the XDR format is read")
    r.p += 2
    version = r.int()
    r.int()
    r.int()
    if version == 3:
        r.string(r.int())
    top = r.item()
    return {t.name: v for t, v in top.items}


def r_class(obj):
    a = getattr(obj, "attributes", {}) or {}
    c = a.get("class")
    return list(c.values) if isinstance(c, RVector) else None


def to_frame(obj) -> pd.DataFrame:
    """An R data frame as a pandas DataFrame; factors become their labels."""
    names = obj.attributes["names"].values
    cols = {}
    for nm, col in zip(names, obj.values):
        v = col.values
        levels = col.attributes.get("levels")
        if levels is not None and col.type == INTSXP:
            lab = np.array(list(levels.values) + [None], dtype=object)
            v = np.asarray(v)
            v = lab[np.where((v == NA_INT) | (v < 1) | (v > len(lab) - 1), len(lab) - 1, v - 1)]
        elif col.type in (INTSXP, LGLSXP):
            v = np.where(np.asarray(v) == NA_INT, np.nan, np.asarray(v, float))
        cols[nm] = v
    return pd.DataFrame(cols)
