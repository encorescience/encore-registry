"""Reads single files out of the zip archives of the paper's Zenodo deposit, without downloading the
archives: the zip directory and then the byte range of the member, checked against its CRC-32.

The deposit is the paper's own (key resources table: doi:10.5281/zenodo.10272874). It is used only for
the claims whose data the dandiset does not hold, and for the claim that links the two.
"""

import http.client
import io
import struct
import time
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import scipy.io
from scipy.io.matlab._mio5 import MatFile5Reader

DOI = "10.5281/zenodo.10272874"
FILES = "https://zenodo.org/api/records/10272874/files"
SIZES = {"Fig01.zip": 996764541, "Fig03.zip": 3024008653, "Fig04.zip": 2370494794,
         "Fig07.zip": 2120617144,
         "SuppFig01.zip": 178408649, "SuppFig05.zip": 2606768152,
         "SuppFig03.zip": 51599421, "SuppFig07.zip": 443331693}   # bytes, from the record
_directories = {}


def _range(archive, first, last, tries=8):
    """Bytes first..last of an archive. Zenodo answers slowly or with a gateway error at times, so a
    failed request is repeated; the last failure is raised."""
    for k in range(tries):
        try:
            request = urllib.request.Request(f"{FILES}/{archive}/content", headers={"Range": f"bytes={first}-{last}"})
            with urllib.request.urlopen(request, timeout=90) as r:
                data = r.read()
            if r.status == 206 and len(data) == last - first + 1:
                return data
            problem = f"status {r.status}, {len(data)} bytes"
        except (OSError, http.client.HTTPException) as e:      # the second when the connection drops during a read
            problem = repr(e)
        time.sleep(3 * (k + 1))
    raise IOError(f"{archive} {first}-{last}: {problem}")


def directory(archive):
    """{member: (offset, compressed size, size, method, crc)} of a zip archive."""
    if archive not in _directories:
        size, tail = SIZES[archive], 262144
        data = _range(archive, size - tail, size - 1)
        end = data.rfind(b"PK\5\6")
        count, _, start = struct.unpack("<HII", data[end + 10:end + 20])
        p, members = start - (size - tail), {}
        for _ in range(count):
            h = struct.unpack("<IHHHHHHIIIHHHHHII", data[p:p + 46])
            name = data[p + 46:p + 46 + h[10]].decode("utf8")
            members[name] = (h[16], h[8], h[9], h[4], h[7])
            p += 46 + h[10] + h[11] + h[12]
        _directories[archive] = {m: v for m, v in members.items() if "__MACOSX" not in m and v[2]}
    return _directories[archive]


def read(archive, member):
    """The contents of one file of an archive."""
    offset, packed, _, method, crc = directory(archive)[member]
    data = _range(archive, offset, offset + 30 + len(member) + 300 + packed)
    a, b = struct.unpack("<HH", data[26:30])
    data = data[30 + a + b:30 + a + b + packed]
    if method == 8:
        data = zlib.decompress(data, -15)
    if zlib.crc32(data) != crc:
        raise IOError(f"{member}: wrong checksum")
    return data


def read_many(archive, members, reduce=lambda member, data: data, workers=6):
    """{member: reduce(member, contents)}, read in parallel; `reduce` keeps only what is needed."""
    directory(archive)
    with ThreadPoolExecutor(workers) as pool:
        return dict(zip(members, pool.map(lambda m: reduce(m, read(archive, m)), members)))


def mat(data, names=None):
    """A MATLAB file (version 5 or 7) as a dictionary of its variables."""
    return {k: v for k, v in scipy.io.loadmat(io.BytesIO(data), squeeze_me=True, struct_as_record=False,
                                             variable_names=names).items() if k[0] != "_"}


def table(data):
    """The columns of the `table` variable of a MATLAB file, as {name: values}. SciPy does not read
    MATLAB table objects; their contents are in the file's subsystem block, which is itself in the
    MATLAB format: a list of columns followed by their names."""
    block = scipy.io.loadmat(io.BytesIO(data), variable_names=["__function_workspace__"])["__function_workspace__"].tobytes()
    reader = MatFile5Reader(io.BytesIO(data[:124] + block[:4] + block[8:]), struct_as_record=False, squeeze_me=True)
    reader.initialize_read()
    reader.mat_stream.seek(128)
    cell = reader.read_var_array(reader.read_var_header()[0], process=False)
    while isinstance(cell, np.ndarray) and cell.dtype == object and cell.size == 1:
        cell = cell.ravel()[0]
    cell = cell.MCOS if hasattr(cell, "MCOS") else cell["MCOS"].item()
    cell = np.asarray(cell).ravel()[0]["_ObjectMetadata"]
    while cell.size == 1:
        cell = cell.ravel()[0]
    cell = cell.ravel()
    return dict(zip([str(name) for name in cell[7]], cell[2].ravel()))
