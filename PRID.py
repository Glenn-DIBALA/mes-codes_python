# -*- coding: utf-8 -*-
"""
Created on Wed Oct 21 13:57:23 2026

@author: utilisateur
"""
# -*- coding: utf-8 -*-
"""
Viscoelastic Modelling for Multilayer Film Extensional Rheology
================================================================
Boîte à outils Python (numpy / scipy / matplotlib) qui implémente les modèles
des 5 documents étudiés :

  [1] M. Serral Serra, thèse URV (2015)          -> Maxwell généralisé + loi de mélange E* = Σ φi Ei*
  [2] Anderson, Dooley, Meijer, Appl. Rheol. 2006 -> Giesekus multimode (rôle de N2, α)
  [3] Zhang, Lamnawar, Maazouz, Maia, JOR 2016    -> additivité série/parallèle, interphase, damping
  [4] Poh, Narimissa, Wagner, Polymers 2021       -> modèle HMMSF (1 paramètre non linéaire : GD)
  [5] Li, Touil, ..., Lamnawar, Rheol. Acta 2024  -> modèle de Macosko (tension interfaciale Γ), paramètre Z

Lancer :  python rheo_multicouche.py      (génère les figures dans ./figures)
Dépendances : pip install numpy scipy matplotlib

Unités SI partout : Pa, s, Pa.s, m, N/m.
"""
import os
import numpy as np
from scipy.optimize import nnls, least_squares
from scipy.integrate import solve_ivp, cumulative_trapezoid
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

FIG_DIR = "figures"
os.makedirs(FIG_DIR, exist_ok=True)


# =============================================================================
# 1. VISCOÉLASTICITÉ LINÉAIRE : spectre de Maxwell discret   [1], [4], [5]
# =============================================================================
def maxwell_moduli(omega, g, tau):
    """G'(ω) et G''(ω) d'un modèle de Maxwell généralisé (éq. 3.14-3.15 de [1], éq. 6-7 de [5])."""
    w = np.asarray(omega)[:, None]
    wt = w * tau[None, :]
    Gp = np.sum(g * wt**2 / (1 + wt**2), axis=1)
    Gpp = np.sum(g * wt / (1 + wt**2), axis=1)
    return Gp, Gpp


def fit_maxwell_spectrum(omega, Gp_exp, Gpp_exp, n_modes=None, tau_min=None, tau_max=None):
    """
    Ajuste un spectre discret {gi, τi} à des données G'(ω), G''(ω).
    Comme dans [1] (§3.3.2) : τi répartis uniformément en log entre τmin et τmax,
    moindres carrés sur les écarts RELATIFS, contrainte gi ≥ 0 (NNLS).
    Règle de [1] : τmin = 1e-2/ωmax, τmax = 1e2/ωmin ; ~1 mode par décade.
    """
    omega = np.asarray(omega)
    if tau_min is None:
        tau_min = 1e-2 / omega.max()
    if tau_max is None:
        tau_max = 1e2 / omega.min()
    if n_modes is None:
        n_modes = int(np.ceil(np.log10(tau_max / tau_min))) + 1
    tau = np.logspace(np.log10(tau_min), np.log10(tau_max), n_modes)
    wt = omega[:, None] * tau[None, :]
    A1 = (wt**2 / (1 + wt**2)) / Gp_exp[:, None]      # erreur relative sur G'
    A2 = (wt / (1 + wt**2)) / Gpp_exp[:, None]        # erreur relative sur G''
    A = np.vstack([A1, A2])
    b = np.ones(A.shape[0])
    g, _ = nnls(A, b)
    keep = g > 0
    return g[keep], tau[keep]


def eta0(g, tau):
    """Viscosité newtonienne η0 = Σ gi τi."""
    return np.sum(g * tau)


def tau_d(g, tau):
    """Temps de désengagement (moyenne en poids) τd = Σ gi τi² / Σ gi τi  (éq. 10 de [4])."""
    return np.sum(g * tau**2) / np.sum(g * tau)


def lve_envelope(t, g, tau):
    """Enveloppe viscoélastique linéaire en élongation (Trouton) : η_E0+(t) = 3 Σ gi τi (1 - e^{-t/τi}) (éq. 8 de [5])."""
    t = np.asarray(t)[:, None]
    return 3 * np.sum(g * tau * (1 - np.exp(-t / tau)), axis=1)


# =============================================================================
# 2. LOIS DE MÉLANGE POUR MULTICOUCHES   [1], [3], [5]
# =============================================================================
def mixing_parallel(phis, props):
    """
    Couches en PARALLÈLE (même déformation, contraintes additives) :
      - [1] éq. 2.1 : E* = Σ φi Ei*        (DMA en traction dans le plan du film)
      - [3] éq. 16  : ηE+ = φA ηE,A+ + φB ηE,B+   (élongation uniaxiale dans le plan des couches)
      - [5] éq. 10  : même règle (Levitt et al. 1997)
    """
    return sum(p * x for p, x in zip(phis, props))


def mixing_series(phis, props):
    """
    Couches en SÉRIE (même contrainte, déformations additives) – cisaillement entre plateaux :
      [3] éq. 9 : 1/G = Σ φi / Gi
    """
    return 1.0 / sum(p / x for p, x in zip(phis, props))


def damping_sigmoid(gamma, a, b):
    """Fonction d'amortissement h(γ) = 1/(1 + a γ^b)  ([3]) ; DE : h = 1/(1 + 4/15 γ²)."""
    return 1.0 / (1.0 + a * np.asarray(gamma) ** b)


def local_strains_series(gamma0, phis, etas):
    """
    Déformation locale de chaque couche lors d'un échelon de cisaillement ([3] éq. 11) :
      γ0,i = (η_tot / ηi) γ0   avec   1/η_tot = Σ φi/ηi
    La couche la moins visqueuse subit une déformation > γ0 (elle peut être non linéaire seule).
    """
    eta_tot = mixing_series(phis, etas)
    return [eta_tot / e * gamma0 for e in etas]


def G_multilayer_nonlinear(t, gamma0, phis, Ge_list, damping_params, etas):
    """
    Module de relaxation non linéaire d'un empilement en cisaillement ([3] éq. 10) :
      φ_tot/G(t,γ0) = Σ φi [1 + ai γ0,i^bi] / Gi,e(t)
    Ge_list : liste de fonctions Gi,e(t) ;  damping_params : liste de (ai, bi).
    """
    g0i = local_strains_series(gamma0, phis, etas)
    inv = 0.0
    for phi, Ge, (a, b), gi in zip(phis, Ge_list, damping_params, g0i):
        inv = inv + phi * (1 + a * gi**b) / Ge(t)
    return 1.0 / inv


def interphase_modulus(G_tot, phis_AB, G_AB, phi_I):
    """
    Module de l'interphase déduit de la mesure ([3] éq. 12) :
      φI/GI = 1/G - φA/GA - φB/GB
    """
    inv = 1.0 / G_tot - sum(p / g for p, g in zip(phis_AB, G_AB))
    return phi_I / inv


# =============================================================================
# 3. GIESEKUS MULTIMODE EN ÉLONGATION UNIAXIALE   [2]
# =============================================================================
def giesekus_uniaxial(t_eval, rate, lam, eta, alpha):
    """
    Démarrage d'élongation uniaxiale à vitesse de Hencky constante ε̇ (rate).
    Pour chaque mode :   τ + λ τ^∇ + (α λ/η) τ·τ = 2 η D        ([2] éq. 3)
    Avec L = diag(ε̇, -ε̇/2, -ε̇/2) :
      λ (dτ11/dt - 2 ε̇ τ11) + τ11 + (αλ/η) τ11² = 2 η ε̇
      λ (dτ22/dt +   ε̇ τ22) + τ22 + (αλ/η) τ22² = -η ε̇
    Retourne ηE+(t) = Σ (τ11 - τ22) / ε̇.
    α = -2 N2/N1 à faible taux de cisaillement : c'est N2 qui pilote les écoulements
    secondaires et le réarrangement des couches dans [2].
    """
    lam, eta, alpha = map(np.asarray, (lam, eta, alpha))
    n = lam.size

    def rhs(_, y):
        a, b = y[:n], y[n:]
        da = (2 * eta * rate - a - alpha * lam / eta * a**2) / lam + 2 * rate * a
        db = (-eta * rate - b - alpha * lam / eta * b**2) / lam - rate * b
        return np.concatenate([da, db])

    sol = solve_ivp(rhs, (0, t_eval[-1]), np.zeros(2 * n), t_eval=t_eval,
                    method="LSODA", rtol=1e-8, atol=1e-6)
    a, b = sol.y[:n], sol.y[n:]
    return np.sum(a - b, axis=0) / rate


# =============================================================================
# 4. MODÈLE HMMSF (Hierarchical Multi-mode Molecular Stress Function)   [4]
# =============================================================================
_xg, _wg = np.polynomial.legendre.leggauss(64)
_X = 0.5 * (_xg + 1)          # x = cos θ ∈ [0, 1]
_W = 0.5 * _wg


def delta_S_uniaxial(lam_stretch):
    """
    S11 - S33 du tenseur d'orientation de Doi-Edwards (IA) en élongation uniaxiale
    d'étirement λ = exp(ε) :   S = < u'u' / |u'|² >,   u' = F·u,  F = diag(λ, λ^-1/2, λ^-1/2).
    Limite petites déformations : 5 (S11 - S33) ≈ 3 ε  (on retrouve η_E = 3η).
    """
    L = np.atleast_1d(lam_stretch)[:, None]
    x2 = _X[None, :] ** 2
    num1 = L**2 * x2
    den = L**2 * x2 + (1 - x2) / L
    S11 = num1 / den
    S33 = 0.5 * ((1 - x2) / L) / den
    return np.sum(_W * (S11 - S33), axis=1)


def hmmsf_weights(g, tau, GD):
    """Fractions massiques diluées wi² = G(τi)/GD si τi > τD, sinon 1   ([4] éq. 5)."""
    G_at = np.array([np.sum(g * np.exp(-ti / tau)) for ti in tau])
    w2 = np.minimum(G_at / GD, 1.0)
    return w2


def hmmsf_uniaxial(t_eval, rate, g, tau, GD, alpha_topo=1/3):
    """
    ηE+(t) au démarrage d'une élongation uniaxiale (ε̇ = rate) avec le modèle HMMSF de [4].
      σ(t) = Σi ∫ (gi/τi) e^{-(t-t')/τi} fi²(t,t') 5 S(t,t') dt'          (éq. 1-2)
      dfi/dt = fi (K:S) - (1/(α τi)) [ (fi-1)(1 - 2/3 wi²) + 2/9 fi² (fi³-1) wi² ]   (éq. 6)
    α = 1/3 pour un fondu linéaire polydisperse (HDPE), α = 1 pour un fondu LCB (LDPE)  (éq. 7)
    En élongation K:S = ε̇ (S11 - S33). La seule inconnue non linéaire est GD (Pa).
    """
    w2 = hmmsf_weights(g, tau, GD)
    t_eval = np.asarray(t_eval)
    s = np.concatenate([[0.0], np.logspace(np.log10(min(1e-4, t_eval[0] / 10)),
                                            np.log10(t_eval[-1]), 3000)])   # « âge » du segment (grille log)
    dS = delta_S_uniaxial(np.exp(rate * s))       # S11 - S33 à la déformation ε̇ s
    sigma = np.zeros_like(t_eval, dtype=float)
    for gi, ti, wi2 in zip(g, tau, w2):
        def rhs(si, f):
            dSi = np.interp(si, s, dS)
            return [f[0] * rate * dSi
                    - (1 / (alpha_topo * ti)) * ((f[0] - 1) * (1 - 2 / 3 * wi2)
                                                 + 2 / 9 * f[0]**2 * (f[0]**3 - 1) * wi2)]
        sol = solve_ivp(rhs, (0, s[-1]), [1.0], t_eval=s, method="LSODA", rtol=1e-8, atol=1e-10)
        f = sol.y[0]
        integrand = (gi / ti) * np.exp(-s / ti) * f**2 * 5 * dS     # segments créés après t=0
        I = cumulative_trapezoid(integrand, s, initial=0.0)
        tail = gi * np.exp(-s / ti) * f**2 * 5 * dS                 # segments présents à t=0
        sigma += np.interp(t_eval, s, I + tail)
    return sigma / rate


# =============================================================================
# 5. MODÈLE DE MACOSKO (Jordan et al. 2019) – contribution de la tension interfaciale   [5]
# =============================================================================
def macosko_eta(t, rate, etaA, etaB, phi, Gamma, N, H0):
    """
    ηE,M+(t) = φ/(φ+1) ηE,A+ + 1/(φ+1) ηE,B+ + Γ (N-1) / (ε̇ H0 e^{-ε̇ t/2})     ([5])
      φ   : rapport volumique A/B à l'état fondu (épaisseurs corrigées des densités)
      Γ   : tension interfaciale (N/m) – paramètre ajustable
      N   : nombre de couches  -> N-1 interfaces
      H0  : épaisseur totale initiale (m) ; l'épaisseur décroît comme e^{-ε̇t/2}
    """
    bulk = phi / (phi + 1) * etaA + 1 / (phi + 1) * etaB
    interf = Gamma * (N - 1) / (rate * H0 * np.exp(-rate * np.asarray(t) / 2))
    return bulk + interf


def phi_melt(H_A, H_B, rhoA_298, rhoA_T, rhoB_298, rhoB_T):
    """φ = X·Y : rapport des épaisseurs à 25 °C corrigé de la dilatation à la fusion ([5])."""
    X = H_A / H_B
    Y = (rhoA_298 / rhoA_T) / (rhoB_298 / rhoB_T)
    return X * Y


def fit_gamma(t, eta_exp, rate, etaA, etaB, phi, N, H0, Gamma0=1e-3):
    """Ajuste Γ (N/m) sur une courbe ηE+(t) expérimentale d'un multicouche (moindres carrés en log)."""
    def res(p):
        return np.log(macosko_eta(t, rate, etaA, etaB, phi, p[0], N, H0)) - np.log(eta_exp)
    r = least_squares(res, [Gamma0], bounds=([0], [1]))
    return r.x[0]


def Z_parameter(eta_M, etaA, etaB, phi):
    """Z = ηE,M+ / [φ/(φ+1) ηE,A+ + 1/(φ+1) ηE,B+]  (éq. 11 de [5]) ; Z > 1 => contribution interfaciale."""
    return eta_M / (phi / (phi + 1) * etaA + 1 / (phi + 1) * etaB)


def weissenberg(rate, lam):
    """Wi = ε̇ λ ; Wi > 1 => orientation/étirement des chaînes ([5], λ = 1/ω au croisement G'=G'')."""
    return rate * lam


def nominal_layer_thickness(phi_i, h_total, n_multipliers):
    """Épaisseur nominale d'une couche i en coextrusion multicouche : h = φi h_tot / 2^n   ([5] éq. 1)."""
    return phi_i * h_total / 2**n_multipliers


# =============================================================================
# 6. OUTILS EXPÉRIMENTAUX (dépouillement SER)   [3], [5]
# =============================================================================
def ser_hencky_rate(Omega, R=5.155e-3, L0=12.72e-3):
    """ε̇H = 2 Ω R / L0  (fixation SER : R = 5,155 mm, L0 = 12,72 mm)."""
    return 2 * Omega * R / L0


def ser_eta_from_force(t, F, rate, A0, rho_s, rho_m):
    """ηE+(t) = F(t) / (ε̇ A(t)),  A(t) = A0 (ρs/ρm)^{2/3} exp(-ε̇ t)."""
    A = A0 * (rho_s / rho_m) ** (2 / 3) * np.exp(-rate * np.asarray(t))
    return np.asarray(F) / (rate * A)


def mshf(eta_E, eta_lve):
    """Facteur de rhéodurcissement maximal MSHF = max(ηE+ / η_LVE+)  ([4] éq. 9)."""
    return np.max(np.asarray(eta_E) / np.asarray(eta_lve))


# =============================================================================
# 7. DÉMONSTRATIONS (données publiées + données synthétiques)
# =============================================================================
# HDPE PE 191-8 à 160 °C — spectre de [4], Table 1 (IRIS) ; GD = 2200 Pa
G_PE = np.array([3.161e5, 6.551e4, 2.153e4, 5.755e3, 1.274e3, 2.290e2, 4.692e1])
T_PE = np.array([6.605e-3, 4.203e-2, 1.856e-1, 8.070e-1, 3.638, 16.95, 99.25])
GD_PE = 2200.0

# Polystyrène à 204 °C — Giesekus 5 modes de [2], Table 1 (η en poise -> Pa.s : ×0.1)
LAM_PS = np.array([1e2, 1e1, 1e0, 1e-1, 1e-2])
ETA_PS = 0.1 * np.array([23740, 97670, 163500, 44640, 8540])
ALPHA_PS = np.array([0.86, 0.48, 0.56, 0.53, 0.51])


def demo_1_spectrum():
    print("\n[Démo 1] Ajustement d'un spectre de Maxwell (données synthétiques bruitées)")
    rng = np.random.default_rng(0)
    w = np.logspace(-2, 2.5, 30)
    Gp, Gpp = maxwell_moduli(w, G_PE, T_PE)
    Gp_n = Gp * (1 + 0.03 * rng.standard_normal(w.size))
    Gpp_n = Gpp * (1 + 0.03 * rng.standard_normal(w.size))
    g, tau = fit_maxwell_spectrum(w, Gp_n, Gpp_n)
    print(f"  {g.size} modes retenus ; η0 ajusté = {eta0(g, tau):.0f} Pa.s (réf. {eta0(G_PE, T_PE):.0f})")
    Gp_f, Gpp_f = maxwell_moduli(w, g, tau)
    fig, ax = plt.subplots(figsize=(5.5, 4))
    ax.loglog(w, Gp_n, "o", ms=4, label="G' « mesuré »")
    ax.loglog(w, Gpp_n, "s", ms=4, label="G'' « mesuré »")
    ax.loglog(w, Gp_f, "-", label="G' ajusté")
    ax.loglog(w, Gpp_f, "--", label="G'' ajusté")
    ax.set_xlabel("ω (rad/s)"); ax.set_ylabel("Module (Pa)")
    ax.set_title("Spectre de Maxwell discret (HDPE, 160 °C)")
    ax.legend(); fig.tight_layout(); fig.savefig(f"{FIG_DIR}/fig1_spectre.png", dpi=200)
    return g, tau


def demo_2_hmmsf():
    print("\n[Démo 2] HMMSF – HDPE PE 191-8, GD = 2200 Pa")
    t = np.logspace(-2, 2, 200)
    fig, ax = plt.subplots(figsize=(5.5, 4))
    ax.loglog(t, lve_envelope(t, G_PE, T_PE), "k-", lw=1, label="Enveloppe LVE 3η+(t)")
    for rate, c in [(0.1, "C0"), (0.5, "C1"), (1.0, "C2"), (5.0, "C3")]:
        tt = t[t * rate <= 4.0]                          # ε_H max ≈ 4 (SER)
        eE = hmmsf_uniaxial(tt, rate, G_PE, T_PE, GD_PE)
        ax.loglog(tt, eE, color=c, label=f"HMMSF ε̇ = {rate} s⁻¹")
        print(f"  ε̇ = {rate:4} s⁻¹ : MSHF = {mshf(eE, lve_envelope(tt, G_PE, T_PE)):.2f}")
    # contrôle du régime linéaire : ε̇ → 0 doit redonner l'enveloppe LVE
    tt = np.logspace(-2, 1, 50)
    err = np.max(np.abs(hmmsf_uniaxial(tt, 1e-4, G_PE, T_PE, GD_PE) / lve_envelope(tt, G_PE, T_PE) - 1))
    print(f"  contrôle linéaire (ε̇ = 1e-4 s⁻¹) : écart max à 3η+ = {100*err:.2f} %")
    ax.set_xlabel("t (s)"); ax.set_ylabel("ηE+ (Pa.s)")
    ax.set_title("Modèle HMMSF – élongation uniaxiale")
    ax.legend(fontsize=8); fig.tight_layout(); fig.savefig(f"{FIG_DIR}/fig2_hmmsf.png", dpi=200)


def demo_3_giesekus():
    print("\n[Démo 3] Giesekus multimode – PS à 204 °C (paramètres de [2])")
    t = np.logspace(-3, 2, 300)
    g_eq, tau_eq = ETA_PS / LAM_PS, LAM_PS                 # gi = ηi/λi
    fig, ax = plt.subplots(figsize=(5.5, 4))
    ax.loglog(t, lve_envelope(t, g_eq, tau_eq), "k-", lw=1, label="Enveloppe LVE")
    for rate, c in [(0.01, "C0"), (0.1, "C1"), (1.0, "C2")]:
        tt = t[t * rate <= 4.0]
        ax.loglog(tt, giesekus_uniaxial(tt, rate, LAM_PS, ETA_PS, ALPHA_PS), color=c,
                  label=f"Giesekus ε̇ = {rate} s⁻¹")
    ax.set_xlabel("t (s)"); ax.set_ylabel("ηE+ (Pa.s)")
    ax.set_title("Giesekus 5 modes – élongation uniaxiale")
    ax.legend(fontsize=8); fig.tight_layout(); fig.savefig(f"{FIG_DIR}/fig3_giesekus.png", dpi=200)
    # effet de α (rapport N2/N1) en mono-mode, comme la Fig. 9 de [2]
    fig, ax = plt.subplots(figsize=(5.5, 4))
    tt = np.logspace(-2, np.log10(4.0), 200)
    for a in [0.01, 0.2, 0.4, 0.6, 0.8]:
        ax.loglog(tt, giesekus_uniaxial(tt, 1.0, [1.0], [1e4], [a]), label=f"α = {a}")
    ax.set_xlabel("t (s)"); ax.set_ylabel("ηE+ (Pa.s)")
    ax.set_title("Giesekus mono-mode, λ = 1 s, ε̇ = 1 s⁻¹ : effet de α")
    ax.legend(fontsize=8); fig.tight_layout(); fig.savefig(f"{FIG_DIR}/fig4_giesekus_alpha.png", dpi=200)


def demo_4_multilayer_macosko():
    print("\n[Démo 4] Multicouche A/B (10/90) : additivité + tension interfaciale (Macosko)")
    rate = 1.0
    t = np.logspace(-2, np.log10(3.5 / rate), 150)
    # couche A : HDPE (HMMSF) ; couche B : PS (Giesekus) — deux lois de comportement différentes
    etaA = hmmsf_uniaxial(t, rate, G_PE, T_PE, GD_PE)
    etaB = giesekus_uniaxial(t, rate, LAM_PS, ETA_PS, ALPHA_PS)
    phi = phi_melt(10, 90, 0.92, 0.76, 1.05, 0.97)       # densités indicatives PE / PS
    H0 = 200e-6
    fig, ax = plt.subplots(figsize=(5.5, 4))
    ax.loglog(t, mixing_parallel([phi/(phi+1), 1/(phi+1)], [etaA, etaB]), "k--", label="Additivité (Γ = 0)")
    for N in [32, 256, 1024, 16384]:
        ax.loglog(t, macosko_eta(t, rate, etaA, etaB, phi, 4e-3, N, H0), label=f"N = {N}, Γ = 4 mN/m")
    ax.set_xlabel("t (s)"); ax.set_ylabel("ηE+ (Pa.s)")
    ax.set_title("Contribution interfaciale vs nombre de couches")
    ax.legend(fontsize=8); fig.tight_layout(); fig.savefig(f"{FIG_DIR}/fig5_macosko.png", dpi=200)

    # identification inverse de Γ sur une « mesure » synthétique bruitée
    rng = np.random.default_rng(1)
    eta_exp = macosko_eta(t, rate, etaA, etaB, phi, 4e-3, 1024, H0) * (1 + 0.05 * rng.standard_normal(t.size))
    G_fit = fit_gamma(t, eta_exp, rate, etaA, etaB, phi, 1024, H0)
    print(f"  Γ identifié = {1e3*G_fit:.2f} mN/m (valeur vraie 4.00 mN/m)")
    Z = Z_parameter(eta_exp, etaA, etaB, phi)
    fig, ax = plt.subplots(figsize=(5.5, 4))
    ax.semilogx(rate * t, Z, ".", label="Z « mesuré » (N = 1024)")
    ax.axhline(1, color="k", lw=0.8)
    ax.set_xlabel("ε_H = ε̇ t"); ax.set_ylabel("Z")
    ax.set_title("Paramètre Z de Jordan et al. / Li et al.")
    ax.legend(); fig.tight_layout(); fig.savefig(f"{FIG_DIR}/fig6_Z.png", dpi=200)
    print(f"  épaisseur nominale LDPE (10 %, 200 µm, n = 9 multiplicateurs) = "
          f"{1e9*nominal_layer_thickness(0.10, 200e-6, 9):.0f} nm")


def demo_5_shear_interphase():
    print("\n[Démo 5] Relaxation en cisaillement d'une bicouche (série) + interphase")
    t = np.logspace(-1, 1.5, 100)
    GA = lambda tt: 3e4 * np.exp(-tt / 10)      # couche A, plus visqueuse (Pa) — spectres illustratifs
    GB = lambda tt: 8e3 * np.exp(-tt / 4)       # couche B, moins visqueuse
    phis, etas = [0.5, 0.5], [3e4 * 10, 8e3 * 4]
    dmp = [(0.69, 1.65), (0.09, 1.84)]          # h(γ) PMMA / PVDF de [3]
    fig, ax = plt.subplots(figsize=(5.5, 4))
    for g0 in [0.05, 0.2, 3.05]:
        G = G_multilayer_nonlinear(t, g0, phis, [GA, GB], dmp, etas)
        loc = local_strains_series(g0, phis, etas)
        ax.loglog(t, G, label=f"γ0 = {g0} (γA = {loc[0]:.2f}, γB = {loc[1]:.2f})")
    ax.set_xlabel("t (s)"); ax.set_ylabel("G(t, γ0) (Pa)")
    ax.set_title("Bicouche en série : modèle de Zhang et al. (éq. 10)")
    ax.legend(fontsize=7); fig.tight_layout(); fig.savefig(f"{FIG_DIR}/fig7_serie.png", dpi=200)


if __name__ == "__main__":
    demo_1_spectrum()
    demo_2_hmmsf()
    demo_3_giesekus()
    demo_4_multilayer_macosko()
    demo_5_shear_interphase()
    print(f"\nFigures enregistrées dans ./{FIG_DIR}/")  
