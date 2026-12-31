"""Fixed arithmetic for the notebooks of this entry. Import it before numpy.

The linear algebra library (OpenBLAS), numpy and the compiled fits (numba) each choose code for the processor they run on,
and the choices round differently. The ICA of this entry stops at a slightly different solution for each, and a few of the
fits on the squared error take another path, which moved results between runs. The settings below give every x86 processor
with AVX2 the same code, and fix the number of threads. The choice of AVX2 is a standard one: it is what the processors of
the usual runners share. Worker processes inherit the settings.

Known problem: on an AMD EPYC 9V74 (with AVX-512) OPENBLAS_CORETYPE="Haswell" ends in a segmentation fault in QR and singular
value decompositions, here in temporal signal space separation. Without it the code runs there and rounds differently."""
import os
import sys

if "numpy" in sys.modules:
    raise RuntimeError("import arithmetic before numpy")
os.environ.update(OPENBLAS_CORETYPE="Haswell", OPENBLAS_NUM_THREADS="4", NUMBA_CPU_NAME="haswell", NUMBA_NUM_THREADS="4",
                  NPY_DISABLE_CPU_FEATURES="X86_V4,AVX512_ICL,AVX512_SPR")


def describe():
    """The settings in force, as the libraries report them."""
    import numba
    from threadpoolctl import threadpool_info
    blas = sorted({(i["architecture"], i["num_threads"]) for i in threadpool_info() if i["internal_api"] == "openblas"})
    return f"OpenBLAS {blas}, numba {numba.config.CPU_NAME} with {numba.get_num_threads()} threads, numpy without {os.environ['NPY_DISABLE_CPU_FEATURES']}"
