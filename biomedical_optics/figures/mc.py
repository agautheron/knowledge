"""Monte Carlo minimal pour les figures des CM4 et CM5.

Milieu semi-infini homogène (z > 0), indice adapté (pas de réflexion de
Fresnel), faisceau pencil beam normal en (0, 0, 0). Algorithme de MCML
(paquets de photons, absorption par perte de poids, fonction de phase de
Henyey-Greenstein, roulette russe), vectorisé avec numpy sur tous les
paquets encore vivants.

Unités : mm et mm^-1.
"""
import numpy as np


def sample_hg(g, xi):
    """Cosinus de l'angle de diffusion tiré selon Henyey-Greenstein."""
    if g == 0:
        return 2 * xi - 1
    tmp = (1 - g * g) / (1 - g + 2 * g * xi)
    return (1 + g * g - tmp * tmp) / (2 * g)


def new_direction(u, cost, psi):
    """Rotation des cosinus directeurs (formules de MCML)."""
    sint = np.sqrt(np.clip(1 - cost**2, 0, None))
    cosp, sinp = np.cos(psi), np.sin(psi)
    ux, uy, uz = u[:, 0], u[:, 1], u[:, 2]
    out = np.empty_like(u)
    vert = np.abs(uz) > 0.99999
    den = np.sqrt(np.where(vert, 1.0, 1 - uz**2))
    out[:, 0] = np.where(vert, sint * cosp,
                         sint * (ux * uz * cosp - uy * sinp) / den + ux * cost)
    out[:, 1] = np.where(vert, sint * sinp,
                         sint * (uy * uz * cosp + ux * sinp) / den + uy * cost)
    out[:, 2] = np.where(vert, np.sign(uz) * cost,
                         -sint * cosp * den + uz * cost)
    return out


def simulate(n_photons, mua, mus, g, rho_edges, r_edges=None, z_edges=None,
             n_tracks=0, seed=0, w_threshold=1e-4, roulette=10):
    """Simule n_photons paquets.

    Renvoie un dictionnaire :
      - "R_rho" : réflectance diffuse par unité de surface (mm^-2) dans les
        anneaux rho_edges ;
      - "exit_rho", "exit_w" : position radiale et poids de sortie de
        chaque paquet (poids nul s'il n'est pas ressorti) ;
      - "A_rz" : énergie absorbée par unité de volume (mm^-3) dans la
        grille cylindrique (r_edges, z_edges), si elle est demandée ;
      - "tracks" : positions successives des n_tracks premiers paquets.
    """
    rng = np.random.default_rng(seed)
    mut = mua + mus
    albedo = mus / mut
    pos = np.zeros((n_photons, 3))
    u = np.tile([0.0, 0.0, 1.0], (n_photons, 1))
    w = np.ones(n_photons)
    alive = np.arange(n_photons)
    exit_rho = np.zeros(n_photons)
    exit_w = np.zeros(n_photons)
    A = None
    if r_edges is not None:
        A = np.zeros((len(r_edges) - 1, len(z_edges) - 1))
    tracks = {k: [pos[k].copy()] for k in range(n_tracks)}

    while alive.size:
        s = -np.log(rng.random(alive.size)) / mut
        p = pos[alive] + s[:, None] * u[alive]
        # sortie par la surface z = 0 (indice adapté : le paquet part)
        out = p[:, 2] < 0
        if out.any():
            ia = alive[out]
            t = pos[ia, 2] / (pos[ia, 2] - p[out, 2])
            pe = pos[ia] + t[:, None] * (p[out] - pos[ia])
            exit_rho[ia] = np.hypot(pe[:, 0], pe[:, 1])
            exit_w[ia] = w[ia]
            for k in ia[ia < n_tracks]:
                tracks[int(k)].append(pe[ia == k][0])
        stay = ~out
        alive, p = alive[stay], p[stay]
        pos[alive] = p
        for k in alive[alive < n_tracks]:
            tracks[int(k)].append(pos[k].copy())
        # absorption : le paquet perd la fraction mua/mut de son poids
        dw = w[alive] * (1 - albedo)
        w[alive] -= dw
        if A is not None:
            r = np.hypot(p[:, 0], p[:, 1])
            h, _, _ = np.histogram2d(r, p[:, 2], [r_edges, z_edges], weights=dw)
            A += h
        # diffusion
        cost = sample_hg(g, rng.random(alive.size))
        psi = 2 * np.pi * rng.random(alive.size)
        u[alive] = new_direction(u[alive], cost, psi)
        # roulette russe
        low = w[alive] < w_threshold
        if low.any():
            il = alive[low]
            win = rng.random(il.size) < 1 / roulette
            w[il] = np.where(win, w[il] * roulette, 0.0)
            alive = alive[w[alive] > 0]

    area = np.pi * np.diff(np.asarray(rho_edges) ** 2)
    hist, _ = np.histogram(exit_rho[exit_w > 0], rho_edges, weights=exit_w[exit_w > 0])
    res = {"R_rho": hist / (n_photons * area), "exit_rho": exit_rho,
           "exit_w": exit_w, "tracks": {k: np.array(v) for k, v in tracks.items()}}
    if A is not None:
        vol = np.pi * np.diff(np.asarray(r_edges) ** 2)[:, None] * np.diff(z_edges)[None, :]
        res["A_rz"] = A / (n_photons * vol)
    return res


# Solutions de la diffusion (Farrell, Patterson et Wilson 1992) ---------------
def diffusion_params(mua, musp, n_rel=1.0):
    """D, mu_eff, z0, zb pour un milieu semi-infini."""
    D = 1 / (3 * (mua + musp))
    mueff = np.sqrt(mua / D)
    z0 = 1 / (mua + musp)
    if n_rel == 1.0:
        A = 1.0
    else:
        r_eff = -1.440 / n_rel**2 + 0.710 / n_rel + 0.668 + 0.0636 * n_rel
        A = (1 + r_eff) / (1 - r_eff)
    zb = 2 * A * D
    return D, mueff, z0, zb


def farrell_R(rho, mua, musp, n_rel=1.0):
    """Réflectance résolue spatialement (mm^-2, par unité de puissance)."""
    D, mueff, z0, zb = diffusion_params(mua, musp, n_rel)
    a = musp / (mua + musp)
    r1 = np.sqrt(z0**2 + rho**2)
    r2 = np.sqrt((z0 + 2 * zb) ** 2 + rho**2)
    return a / (4 * np.pi) * (z0 * (mueff + 1 / r1) * np.exp(-mueff * r1) / r1**2
                              + (z0 + 2 * zb) * (mueff + 1 / r2) * np.exp(-mueff * r2) / r2**2)


def tpsf_R(rho, t, mua, musp, n=1.4, n_rel=1.0):
    """Réflectance résolue en temps (mm^-2 ps^-1), t en ps."""
    D, _, z0, zb = diffusion_params(mua, musp, n_rel)
    c = 0.299792458 / n                      # mm/ps
    r1 = z0**2 + rho**2
    r2 = (z0 + 2 * zb) ** 2 + rho**2
    pre = 0.5 * (4 * np.pi * D * c) ** -1.5 * t ** -2.5 * np.exp(-mua * c * t)
    return pre * (z0 * np.exp(-r1 / (4 * D * c * t))
                  + (z0 + 2 * zb) * np.exp(-r2 / (4 * D * c * t)))
