"""A re-implementation of the RNN of Kim, Daie & Li (2024), Methods, "Recurrent neural networks".

Taken from the Methods: 50 units; tau = 200 ms; f(x) = tanh(x); recurrent weights W drawn from a
Gaussian and scaled to a maximum eigenvalue of 0.9 (read as the largest eigenvalue modulus); two
input vectors (anterior, posterior) with entries drawn from a Gaussian of mean 0 and s.d. 0.3,
given during the sample epoch only; a simulation of 2 s, a 1 s sample epoch then a 1 s delay
epoch, t = 0 at the end of the delay (Methods, "Modelling"); fixed Gaussian readout vectors W_R
and W_L ("dense"), or a readout from 2 units ("sparse", the variant of Extended Data Fig. 11a);
only W trained, by backpropagation through time, for 100 iterations; the correct readout trained
to a linear ramp from the start of the sample epoch and the incorrect one to zero; context 1 maps
anterior to lick left and posterior to lick right, context 2 the reverse, and context 1' is
context 1 again; CD_Delay is lick right minus lick left activity at t = 0 ("Modelling"),
normalized here so that the dot product of two CDs is their cosine (Fig. 6d plots a dot product).

Assumptions (the display equations are missing from the text read, and the model code is not
published):
- dynamics, reading "rate": tau dr/dt = -r + f(W r + I); reading "current": tau dx/dt = -x +
  W f(x) + I with r = f(x). Both are standard rate-network forms.
- Euler steps of dt = 10 ms, r(0) = 0, W ~ N(0, 1/N) before scaling.
- readout entries Gaussian with s.d. readout_sd. The Methods say only "Gaussian random readout
  vectors", and this scale, relative to the rates bounded by tanh, decides how far the trained
  activity lies along the readout. The default 1/sqrt(N) is one reading; the notebook runs s.d.
  0.1/sqrt(N) to 1 (N(0, 1), the plain reading of "Gaussian").
- ramp amplitude 1 at t = 0 (the paper gives no value); readings 0.5 and 2 are run.
- loss, the mean squared error of both readouts over all time steps; optimizer Adam (the field's
  usual choice for BPTT) with learning rate 0.01, one full batch of the two trial types per
  iteration; readings with learning rate 0.003 and with 1000 iterations are run.
Random draws use the generator the notebook passes in, seeded from the claim (protocol, step 3).
"""
import numpy as np


def train_network(rng, n=50, tau=0.2, dt=0.01, t_sample=1.0, t_delay=1.0, max_eig=0.9, input_sd=0.3,
                  amp=1.0, iters=100, lr=0.01, sparse=False, form="rate", readout_sd=None):
    """Train one network in context 1, then 2, then 1'. Returns losses, CDs and readouts."""
    n_t = int(round((t_sample + t_delay) / dt))
    n_s = int(round(t_sample / dt))
    a = dt / tau
    W = rng.normal(0, 1 / np.sqrt(n), (n, n))
    W *= max_eig / np.max(np.abs(np.linalg.eigvals(W)))
    inputs = rng.normal(0, input_sd, (2, n))  # row 0 anterior, row 1 posterior
    if sparse:
        w_r, w_l = np.zeros(n), np.zeros(n)
        w_r[0], w_l[1] = 1.0, 1.0
    else:
        sd = 1 / np.sqrt(n) if readout_sd is None else readout_sd
        w_r, w_l = rng.normal(0, sd, n), rng.normal(0, sd, n)
    ramp = amp * np.arange(1, n_t + 1) / n_t

    def targets(ctx):
        t_r, t_l = np.zeros((2, n_t)), np.zeros((2, n_t))
        if ctx == 1:
            t_l[0], t_r[1] = ramp, ramp
        else:
            t_r[0], t_l[1] = ramp, ramp
        return t_r, t_l

    def run(W):
        """States s (r for "rate", x for "current") and rates r, shape (2, n_t + 1, n)."""
        s = np.zeros((2, n_t + 1, n))
        for t in range(n_t):
            inp = inputs if t < n_s else 0 * inputs
            if form == "rate":
                s[:, t + 1] = (1 - a) * s[:, t] + a * np.tanh(s[:, t] @ W.T + inp)
            else:
                s[:, t + 1] = (1 - a) * s[:, t] + a * (np.tanh(s[:, t]) @ W.T + inp)
        return s, (s if form == "rate" else np.tanh(s))

    def loss_grad(W, ctx):
        t_r, t_l = targets(ctx)
        s, r = run(W)
        e_r, e_l = r[:, 1:] @ w_r - t_r, r[:, 1:] @ w_l - t_l
        loss = (e_r ** 2 + e_l ** 2).mean()
        c = 2 / e_r.size
        g_out = c * (e_r[..., None] * w_r + e_l[..., None] * w_l)  # dL/dr at steps 1..n_t
        gW, g = np.zeros_like(W), np.zeros((2, n))
        for t in range(n_t - 1, -1, -1):
            if form == "rate":
                g = g + g_out[:, t]  # dL/dr_{t+1}
                inp = inputs if t < n_s else 0 * inputs
                h = np.tanh(s[:, t] @ W.T + inp)
                d = a * g * (1 - h ** 2)
                gW += d.T @ s[:, t]
                g = (1 - a) * g + d @ W
            else:
                g = g + g_out[:, t] * (1 - r[:, t + 1] ** 2)  # dL/dx_{t+1}
                gW += a * g.T @ r[:, t]
                g = (1 - a) * g + (a * g @ W) * (1 - r[:, t] ** 2)
        return loss, gW, r

    def adam(W, ctx):
        m, v, hist = np.zeros_like(W), np.zeros_like(W), []
        for i in range(1, iters + 1):
            loss, g, _ = loss_grad(W, ctx)
            hist.append(loss)
            m = 0.9 * m + 0.1 * g
            v = 0.999 * v + 0.001 * g * g
            W = W - lr * (m / (1 - 0.9 ** i)) / (np.sqrt(v / (1 - 0.999 ** i)) + 1e-8)
        loss, _, r = loss_grad(W, ctx)
        hist.append(loss)
        return W, hist, r

    def cd(r, ctx):
        right, left = (r[1, -1], r[0, -1]) if ctx == 1 else (r[0, -1], r[1, -1])
        v = right - left
        return v / np.linalg.norm(v)

    W1, h1, r1 = adam(W, 1)
    W2, h2, r2 = adam(W1, 2)
    W3, h3, r3 = adam(W2, 1)
    readout = w_r - w_l
    return {
        "loss_start_1": h1[0], "loss_end_1": h1[-1], "loss_start_2": h2[0], "loss_end_2": h2[-1],
        "loss_end_1prime": h3[-1],
        "dot_1_2": float(cd(r1, 1) @ cd(r2, 2)), "dot_1_1prime": float(cd(r1, 1) @ cd(r3, 1)),
        "cos_cd1_readout": float(cd(r1, 1) @ readout / np.linalg.norm(readout)),
        "cos_cd2_readout": float(cd(r2, 2) @ readout / np.linalg.norm(readout)),
        "B_ctx1_ant_post": (r1[:, -1] @ readout).tolist(), "B_ctx2_ant_post": (r2[:, -1] @ readout).tolist(),
    }
