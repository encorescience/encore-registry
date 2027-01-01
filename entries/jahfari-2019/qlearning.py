"""Q-learning with two learning rates and its hierarchical Bayesian fit (M1, M2 of claims/jahfari-2019.yaml).

Model and priors are the paper's (Methods, Reinforcement Learning Model; Bayesian Hierarchical Estimation
Procedure): mu ~ N(0,1), sigma ~ U(1,1.5), probit-transformed subject parameters z ~ N(mu, sigma),
alpha = Phi(z), beta = 100 Phi(z). NumPyro's NUTS sampler stands in for Stan's, which needs a compiler
(same algorithm; a deviation), and z is written as mu + sigma * eps. Subject parameters are the mode of each
posterior (Fit_Q2alphaStan.R). Omitted trials are skipped.
"""
import os

os.environ.setdefault("XLA_FLAGS", "--xla_force_host_platform_device_count=4 --xla_cpu_multi_thread_eigen=false "
                      "intra_op_parallelism_threads=1")
import jax
import jax.numpy as jnp
import numpy as np
import numpyro
import numpyro.distributions as dist
from jax.scipy.stats import norm
from numpyro.infer import MCMC, NUTS
from scipy.stats import gaussian_kde

numpyro.set_host_device_count(4)
LET = "ABCDEF"


def arrays(learn):
    """(chosen, other, reward, valid) as subjects x trials from the learning events of each participant."""
    n = max(len(d) for d in learn.values())
    C, O, R, V = (np.zeros((len(learn), n), int) for _ in range(4))
    for s, d in enumerate(learn.values()):
        ok = (d.Response != "omission").values
        for t in np.nonzero(ok)[0]:
            c = d.Choice.iat[t]; p = d.Pair.iat[t].upper(); o = p.replace(c, "")
            C[s, t], O[s, t], R[s, t], V[s, t] = LET.index(c), LET.index(o), int(d.Balance.iat[t] > 0), 1
    return C, O, R, V


def _loglik(ag, al, beta, C, O, R, V, q0):
    ix = jnp.arange(C.shape[0])

    def step(Q, x):
        c, o, r, v = x
        qc, qo = Q[ix, c], Q[ix, o]
        ll = v * jax.nn.log_sigmoid(beta * (qc - qo))
        a = jnp.where(r == 1, ag, al)
        return Q.at[ix, c].add(v * a * (r - qc)), ll

    _, ll = jax.lax.scan(step, jnp.full((C.shape[0], 6), q0), (C.T, O.T, R.T, V.T))
    return ll.sum()


def _model(C, O, R, V, q0):
    mu = numpyro.sample("mu", dist.Normal(0, 1).expand([3]))
    sd = numpyro.sample("sd", dist.Uniform(1, 1.5).expand([3]))
    eps = numpyro.sample("eps", dist.Normal(0, 1).expand([C.shape[0], 3]))
    p = numpyro.deterministic("p", norm.cdf(mu + sd * eps))
    numpyro.factor("ll", _loglik(p[:, 0], p[:, 1], 100 * p[:, 2], C, O, R, V, q0))


def fit(learn, q0, seed, warmup=500, samples=750):
    """Subject parameters (alpha_gain, alpha_loss, beta) as posterior modes, with convergence measures."""
    data = arrays(learn)
    m = MCMC(NUTS(_model, target_accept_prob=0.85), num_warmup=warmup, num_samples=samples, num_chains=4,
             chain_method="parallel", progress_bar=False)
    m.run(jax.random.PRNGKey(seed), *data, q0)
    g = m.get_samples(group_by_chain=True)
    gr = numpyro.diagnostics.gelman_rubin
    rp = np.asarray(gr(np.asarray(g["p"])))
    rhat = {"group": float(max(np.max(gr(np.asarray(g[k]))) for k in ("mu", "sd"))), "subject": float(rp.max()),
            "over_1.1": np.argwhere(rp > 1.1).tolist(),
            "chain_means": [np.asarray(g["p"])[:, :, i, k].mean(1).round(3).tolist() for i, k in np.argwhere(rp > 1.1)]}
    P = np.asarray(m.get_samples()["p"], float)
    mode = np.empty(P.shape[1:])
    for s in range(P.shape[1]):
        for k in range(3):
            x = P[:, s, k]
            grid = np.linspace(x.min(), x.max(), 400)
            mode[s, k] = grid[np.argmax(gaussian_kde(x)(grid))]
    mode[:, 2] *= 100
    return mode, rhat, int(m.get_extra_fields()["diverging"].sum())


def replay(d, ag, al, q0):
    """Trial values under given parameters: Q chosen, Q unchosen, RPE per trial, and the final Q of A to F."""
    Q = np.full(6, float(q0)); out = np.zeros((len(d), 3))
    for t, (p, c, r, b) in enumerate(zip(d.Pair, d.Choice, d.Response, d.Balance)):
        if r == "omission":
            continue
        i = LET.index(c); o = LET.index(p.upper().replace(c, ""))
        rr = float(b > 0); pe = rr - Q[i]
        out[t] = Q[i], Q[o], pe
        Q[i] += (ag if rr else al) * pe
    return out, Q


SCHEME = np.array([0.8, 0.2, 0.7, 0.3, 0.6, 0.4])   # chance of "correct" for A to F (Methods)


def simulate(d, ag, al, beta, q0, rng, nsim=1):
    """Choices of nsim simulated learners on the participant's own sequence of pairs; 1 = better face."""
    Q = np.full((nsim, 6), float(q0)); ok = np.zeros((nsim, len(d))); ix = np.arange(nsim)
    for t, p in enumerate(d.Pair):
        a, b = sorted(LET.index(x) for x in p.upper())      # a is the better face of the pair
        pa = 1 / (1 + np.exp(-beta * (Q[:, a] - Q[:, b])))
        c = np.where(rng.random(nsim) < pa, a, b)
        r = (rng.random(nsim) < SCHEME[c]).astype(float)
        ok[:, t] = c == a
        Q[ix, c] += np.where(r == 1, ag, al) * (r - Q[ix, c])
    return ok
