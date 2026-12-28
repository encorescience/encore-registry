"""Weka's classifiers and the paper's two validations, for the claims of Miltiadous et al. (2021).

The classifiers are Weka 3.8.5's own (Section 2.2, paragraph 3 names that version), run in a Java virtual machine
inside this process. The jars come from Maven Central, checked by SHA-256; the Java runtime is the jdk4py package.

M6 of the claims file (settings of Section 4, paragraph 8; everything else is Weka's default, an assumption):
  J48   reduced error pruning (-R), 3 folds; w3 gives it the 8 folds
  RF    100 trees; w1 maximum depth 8, w2 8 backfitting folds, w3 defaults
  ANN   MultilayerPerceptron: 69 hidden units, rate 0.3, momentum 0.2, 500 passes
  SVM   SMO, linear kernel, C = 1. NB, NaiveBayes. kNN, IBk with k = 1 (3 and 5 are variants).

kNN is computed here as IBk does it (`knn_guess`), and checked against IBk in the notebook, because it is faster.
Weka's MultilayerPerceptron needs about 20 minutes per fit here, so `mlp_fit` is a compiled port of it: same
random numbers, order, normalisation and updates. In double precision it gives Weka's probabilities after 5 passes;
the runs use single precision for speed. The notebook checks both, and compares the answers after all 500 passes.
It is compiled for a fixed instruction set, so that the same seeds give the same numbers on another x86 processor.
"""
import concurrent.futures
import hashlib
import os
import tempfile
import urllib.request

# The perceptron is compiled for one fixed instruction set (AVX2 with FMA, which every current x86 server has), not for
# the processor it happens to run on. Its sums are vectorised, so their rounding depends on the instructions, and after
# 500 passes that moved accuracies by points between machines. Numba reads these two settings when it is imported.
os.environ["NUMBA_CPU_NAME"], os.environ["NUMBA_CPU_FEATURES"] = "haswell", "+avx2,+fma"

import jdk4py
import jpype
import numba
import numpy as np

WORKERS = 4
MAVEN = "https://repo1.maven.org/maven2/"
JARS = {
    "nz/ac/waikato/cms/weka/weka-stable/3.8.5/weka-stable-3.8.5.jar":
        "bc32e44d79a834cf231f81031a4173b373b0bd72970315f4d09e7c83f8bac8a2",
    "nz/ac/waikato/cms/weka/thirdparty/bounce/0.18/bounce-0.18.jar":
        "bffff1505335c02256b7ab2ccffbe4aa4d3ac9fe14c17557809b7c9d99d666ca",
    "com/googlecode/matrix-toolkits-java/mtj/1.0.4/mtj-1.0.4.jar":
        "27a53db335bc6af524b30f97ec3fb4b6df65e7648d70e752447c7dd9bc4697c8",
    "com/googlecode/netlib-java/netlib-java/1.1/netlib-java-1.1.jar":
        "814b9cf2425bd05d836055a7293a227c297c65126bb091fa50230905421b8126",
    "net/sourceforge/f2j/arpack_combined_all/0.1/arpack_combined_all-0.1.jar":
        "9964fb948ef213548a79b23dd480af9d72f1450824fa006bbfea211ac1ffa6dc",
    "com/github/vbmacher/java-cup-runtime/11b-20160615/java-cup-runtime-11b-20160615.jar":
        "5c01edb6a4371f601a1de816f36cd7da47cb8a34ecc99eac5fe7ed660854b559",
}
SPECS = {
    "J48": ("trees.J48", "-R -N 3 -M 2 -Q {seed}"),
    "J48 w3": ("trees.J48", "-R -N 8 -M 2 -Q {seed}"),
    "RF": ("trees.RandomForest", "-depth 8 -S {seed}"),
    "RF w2": ("trees.RandomForest", "-N 8 -S {seed}"),
    "RF w3": ("trees.RandomForest", "-S {seed}"),
    "SVM": ("functions.SMO", ""),
    "NB": ("bayes.NaiveBayes", ""),
    "kNN": ("lazy.IBk", "-K 1"),
    "kNN k=3": ("lazy.IBk", "-K 3"),
    "kNN k=5": ("lazy.IBk", "-K 5"),
}
NAMES = {"J48": "decision trees", "RF": "random forests", "ANN": "ANN", "SVM": "SVM", "NB": "Naive Bayes", "kNN": "kNN"}


def start():
    if jpype.isJVMStarted():
        return
    folder = tempfile.mkdtemp()
    paths = []
    for path, digest in JARS.items():
        with urllib.request.urlopen(MAVEN + path, timeout=180) as r:
            jar = r.read()
        if hashlib.sha256(jar).hexdigest() != digest:
            raise ValueError(f"checksum of {path}")
        paths.append(os.path.join(folder, path.split("/")[-1]))
        with open(paths[-1], "wb") as out:
            out.write(jar)
    jpype.startJVM(str(jdk4py.JAVA_HOME / "lib" / "server" / "libjvm.so"), "-Xmx6g", "-XX:+UseParallelGC",
                   "-Djava.awt.headless=true", classpath=paths)


def java_seed(seed):
    """Weka takes a Java int; the protocol's seeds are unsigned 32-bit, so the top bit is dropped."""
    return int(seed) & 0x7FFFFFFF


class Table:
    """The epochs of one two-class problem, by participant, as Weka instances. Class 0 is the positive class."""

    def __init__(self, blocks, labels, classes):
        J = jpype.JClass
        self.blocks = [np.asarray(b, float) for b in blocks]
        self.labels, self.classes = np.asarray(labels), classes
        self.y = np.array([classes.index(g) for g in labels])
        attributes = J("java.util.ArrayList")()
        for k in range(self.blocks[0].shape[1]):
            attributes.add(J("weka.core.Attribute")(f"f{k}"))
        values = J("java.util.ArrayList")()
        for c in classes:
            values.add(c)
        attributes.add(J("weka.core.Attribute")("class", values))
        self.empty = J("weka.core.Instances")("epochs", attributes, 0)
        self.empty.setClassIndex(self.blocks[0].shape[1])
        Dense, row = J("weka.core.DenseInstance"), jpype.JArray(jpype.JDouble)
        self.java = []
        for b, y in zip(self.blocks, self.y):
            part = J("weka.core.Instances")(self.empty, len(b))
            for r in np.column_stack([b, np.full(len(b), float(y))]):
                part.add(Dense(1.0, row(r)))
            self.java.append(part)

    def join(self, members):
        out = jpype.JClass("weka.core.Instances")(self.empty, int(sum(len(self.blocks[k]) for k in members)))
        for k in members:
            out.addAll(self.java[k])
        return out

    def arrays(self, members):
        return (np.concatenate([self.blocks[k] for k in members]),
                np.concatenate([np.full(len(self.blocks[k]), self.y[k]) for k in members]))


def _classifier(name, seed):
    cls, options = SPECS[name]
    model = jpype.JClass("weka.classifiers." + cls)()
    model.setOptions(jpype.JArray(jpype.JString)(options.format(seed=java_seed(seed)).split()))
    return model


def _confusion(name, train, test, seed):
    model = _classifier(name, seed)
    model.buildClassifier(train)
    ev = jpype.JClass("weka.classifiers.Evaluation")(train)
    ev.evaluateModel(model, test)
    return np.array(ev.confusionMatrix())


# --- the perceptron -----------------------------------------------------------------------------------

@numba.njit(cache=False)
def _java_random(seed, n):
    """Weka's use of java.util.Random(seed): the shuffled order of n rows, and the generator's state after it."""
    mask = (1 << 48) - 1
    s = (seed ^ 0x5DEECE66D) & mask
    order = np.arange(n)
    for j in range(n - 1, 0, -1):
        bound = j + 1
        while True:
            s = (s * 0x5DEECE66D + 0xB) & mask
            bits = s >> 17
            if bound & (bound - 1) == 0:
                value = (bound * bits) >> 31
                break
            value = bits % bound
            if bits - value + bound - 1 < (1 << 31):
                break
        order[j], order[value] = order[value], order[j]
    return order, s


@numba.njit(cache=False)
def _java_doubles(s, n):
    mask = (1 << 48) - 1
    out = np.empty(n)
    for k in range(n):
        s = (s * 0x5DEECE66D + 0xB) & mask
        a = s >> 22
        s = (s * 0x5DEECE66D + 0xB) & mask
        out[k] = ((a << 27) + (s >> 21)) * (1.0 / (1 << 53))
    return out


@numba.njit(fastmath=True, nogil=True, cache=False)
def _mlp_train(X, y, order, W, b, V, c, epochs, rate, momentum):
    n_in, n_hid = X.shape[1], W.shape[0]
    dW, db, dV, dc = np.zeros_like(W), np.zeros_like(b), np.zeros_like(V), np.zeros_like(c)
    h, e, o = np.zeros_like(b), np.zeros_like(b), np.zeros_like(c)
    one = X.dtype.type(1)
    for _ in range(epochs):
        for r in order:
            x = X[r]
            for j in range(n_hid):
                z = b[j]
                wj = W[j]
                for i in range(n_in):
                    z += wj[i] * x[i]
                h[j] = 0 if z < -45 else (1 if z > 45 else one / (one + np.exp(-z)))
            for k in range(2):
                z = c[k]
                for j in range(n_hid):
                    z += V[k, j] * h[j]
                p = 0 if z < -45 else (1 if z > 45 else one / (one + np.exp(-z)))
                o[k] = ((one if y[r] == k else 0) - p) * p * (one - p)
            for j in range(n_hid):
                e[j] = (o[0] * V[0, j] + o[1] * V[1, j]) * h[j] * (one - h[j])
            for k in range(2):
                g = rate * o[k]
                dc[k] = g + momentum * dc[k]
                c[k] += dc[k]
                for j in range(n_hid):
                    dV[k, j] = g * h[j] + momentum * dV[k, j]
                    V[k, j] += dV[k, j]
            for j in range(n_hid):
                g = rate * e[j]
                db[j] = g + momentum * db[j]
                b[j] += db[j]
                wj, dj = W[j], dW[j]
                for i in range(n_in):
                    d = g * x[i] + momentum * dj[i]
                    dj[i] = d
                    wj[i] += d


def mlp_fit(X, y, seed, epochs=500, dtype=np.float32):
    """Weka's MultilayerPerceptron with its defaults; returns a function giving the probability of class 1."""
    n, p = X.shape
    hidden = (p + 2) // 2
    low, high = X.min(0), X.max(0)
    base, span = (high + low) / 2, np.where(high > low, (high - low) / 2, 1.0)
    order, state = _java_random(java_seed(seed), n)
    draws = (_java_doubles(state, 2 + hidden + p * hidden + 2 * hidden) * .1 - .05).astype(dtype)
    c, b = draws[:2].copy(), draws[2:2 + hidden].copy()
    W = np.ascontiguousarray(draws[2 + hidden:2 + hidden + p * hidden].reshape(p, hidden).T)
    V = np.ascontiguousarray(draws[2 + hidden + p * hidden:].reshape(hidden, 2).T)
    scaled = np.ascontiguousarray(((X - base) / span).astype(dtype))
    _mlp_train(scaled, np.asarray(y, np.int64), order, W, b, V, c, epochs, dtype(0.3), dtype(0.2))

    def predict(Z):
        with np.errstate(over="ignore"):
            hid = 1 / (1 + np.exp(-(((Z - base) / span) @ W.T.astype(float) + b)))
            out = 1 / (1 + np.exp(-(hid @ V.T.astype(float) + c)))
        return out[:, 1] / out.sum(1)
    return predict


def knn_guess(Xtr, ytr, Xte, k=1):
    """The class IBk gives each test row: Euclidean distance on attributes scaled by their range, majority of k.
    As in IBk, the range is the training rows' and widens with each test row met."""
    centre = Xtr.mean(0)
    a, b = Xtr - centre, Xte - centre
    low = np.minimum(np.minimum.accumulate(b, 0), a.min(0))
    high = np.maximum(np.maximum.accumulate(b, 0), a.max(0))
    new = np.flatnonzero(((np.diff(low, axis=0) != 0) | (np.diff(high, axis=0) != 0)).any(1)) + 1
    squares, guess = a ** 2, np.empty(len(b), int)
    starts = np.unique(np.r_[0, new, np.arange(0, len(b), 500)])
    for s, e in zip(starts, np.r_[starts[1:], len(b)]):
        span = high[s] - low[s]
        w = np.where(span > 0, 1 / np.where(span > 0, span, 1) ** 2, 0)
        d = squares @ w - 2 * (b[s:e] * w) @ a.T
        near = np.argpartition(d, k, axis=1)[:, :k]
        guess[s:e] = ytr[near].mean(1) > 0.5
    return guess


def _count(truth, guess):
    return np.array([[np.sum((truth == a) & (guess == b)) for b in (0, 1)] for a in (0, 1)])


def _array_confusion(name, Xtr, ytr, Xte, yte, seed, epochs):
    if name.startswith("kNN"):
        return _count(yte, knn_guess(Xtr, ytr.astype(int), Xte, int(name.partition("=")[2] or 1)))
    return _count(yte, (mlp_fit(Xtr, ytr, seed, epochs)(Xte) > 0.5).astype(int))


# --- validations (M7) ---------------------------------------------------------------------------------

def pairs_p2(table):
    """One iteration per patient, paired in list order, the smaller class used again when it runs out (p2).
    The first min(n0, n1) of them are the pairs of p3."""
    a, b = np.flatnonzero(table.y == 0), np.flatnonzero(table.y == 1)
    n = len(a) if table.classes[1] == "CN" else max(len(a), len(b))
    return [(a[k % len(a)], b[k % len(b)]) for k in range(n)]


def _slowest_first(name):
    """The order in which fits are started, so that the four workers finish together. It changes no result."""
    return ["ANN", "RF", "SVM", "J48", "kNN", "NB"].index(name.split(" ")[0])


def lopo(table, names, pairs, seeds, epochs=500):
    """{(name, seed): confusion counts, iterations x 2 x 2 (truth, answer)}, all epochs of the pair held out."""
    everyone = range(len(table.blocks))

    def one(job):
        name, seed, pair = job
        rest = [k for k in everyone if k not in pair]
        if name.startswith(("ANN", "kNN")):
            return _array_confusion(name, *table.arrays(rest), *table.arrays(pair), seed, epochs)
        return _confusion(name, table.join(rest), table.join(pair), seed)
    jobs = [(n, s, pair) for n in sorted(names, key=_slowest_first) for s in seeds[n] for pair in pairs]
    with concurrent.futures.ThreadPoolExecutor(WORKERS) as pool:
        done = list(pool.map(one, jobs))
    out = {}
    for (n, s, _), m in zip(jobs, done):
        out.setdefault((n, s), []).append(m)
    return {(n, s): np.stack(out[n, s]) for n in names for s in seeds[n]}


def kfold(table, names, seeds, epochs=500, folds=10, use=None):
    """Weka's stratified cross-validation over epochs, with the folds and shuffles of its crossValidateModel (the
    notebook checks this); confusion counts pooled over folds. `use` gives the folds to run for a classifier (all by
    default)."""
    J = jpype.JClass

    def split(seed):
        data = table.join(range(len(table.blocks)))
        rng = J("java.util.Random")(java_seed(seed))
        data.randomize(rng)
        data.stratify(folds)
        return data, [data.trainCV(folds, k, rng) for k in range(folds)]   # one generator, continued over the folds

    shuffled = {seed: split(seed) for seed in sorted({s for n in names for s in seeds[n]})}

    def one(job):
        name, seed, k = job
        data, trains = shuffled[seed]
        train, test = trains[k], data.testCV(folds, k)
        if name in ("ANN", "kNN", "kNN k=3", "kNN k=5"):
            get = lambda d: np.array([np.array(d.attributeToDoubleArray(i)) for i in range(d.numAttributes())]).T
            a, b = get(train), get(test)
            return _array_confusion(name, a[:, :-1], a[:, -1], b[:, :-1], b[:, -1], seed, epochs)
        return _confusion(name, train, test, seed)
    jobs = [(n, s, k) for n in names for s in seeds[n] for k in (use or {}).get(n, range(folds))]
    jobs.sort(key=lambda job: _slowest_first(job[0]))
    with concurrent.futures.ThreadPoolExecutor(WORKERS) as pool:
        done = list(pool.map(one, jobs))
    out = {}
    for (n, s, _), m in zip(jobs, done):
        out[n, s] = out.get((n, s), 0) + m
    return {(n, s): out[n, s] for n in names for s in seeds[n]}


def scores(counts):
    """Accuracy, sensitivity and specificity in % (Equations 1 to 3); class 0 is positive."""
    m = np.asarray(counts, float)
    return (100 * (m[..., 0, 0] + m[..., 1, 1]) / m.sum((-1, -2)), 100 * m[..., 0, 0] / m[..., 0, :].sum(-1),
            100 * m[..., 1, 1] / m[..., 1, :].sum(-1))


def summary(counts):
    """Mean and SD (divisor N, Equation 4) over iterations, and the readings of sensitivity and specificity: (a)
    averaged over iterations, (b) from the counts summed over them. `larger` is the mean accuracy of always
    answering the larger class of each test set."""
    acc, sens, spec = scores(counts)
    pooled = scores(counts.sum(0))
    larger = 100 * counts.sum(2).max(1) / counts.sum((1, 2))
    return {"n": len(acc), "mean": acc.mean(), "sd": acc.std(), "min": acc.min(), "max": acc.max(),
            "sens_a": sens.mean(), "spec_a": spec.mean(), "sens_b": pooled[1], "spec_b": pooled[2],
            "larger": larger.mean()}


def rotated(table, shifts):
    """Pairs of held-out participants for an estimate of p1: the k-th participant of the first class with the
    (k + shift)-th of the second, for each shift. Each shift adds pairs that no other one has."""
    a, b = np.flatnonzero(table.y == 0), np.flatnonzero(table.y == 1)
    return [(a[k], b[(k + s) % len(b)]) for s in shifts for k in range(len(a))]


def spread(pairs, n):
    """n of the pairs, evenly spaced along the list."""
    return [pairs[k] for k in np.unique(np.linspace(0, len(pairs) - 1, n).round().astype(int))]
