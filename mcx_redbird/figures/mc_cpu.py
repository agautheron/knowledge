"""Monte Carlo CPU simplifié (référence pour les figures, ce n'est PAS MCX).

Milieu semi-infini z > 0, diffusion isotrope (g = 0), indice n_in à
l'intérieur et 1 à l'extérieur (réflexion de Fresnel non polarisée à la
surface). Faisceau pinceau en (0, 0, 0) dirigé vers +z.

Méthode « blanche » : on simule sans absorption et on enregistre la
longueur de chemin L de chaque photon ; le poids exp(-mua L) est appliqué
ensuite, ce qui donne tous les mua avec une seule simulation (comme le
rejeu des photons détectés de MCX).

Tallies :
- photons ressortis : rayon rho et longueur de chemin L ;
- fluence pour un mua donné, en (rho, z), par l'estimateur de longueur ;
- sensibilité (jacobien en mua) d'un détecteur annulaire rho_d ± drho/2,
  ramenée dans le plan (x, z) par rotation autour de l'axe.
"""
import numpy as np
from numba import njit


@njit(cache=True)
def _fresnel(ci, n1, n2):
    """Réflectance de Fresnel non polarisée, ci = cos(incidence)."""
    s = n1 / n2 * np.sqrt(max(0.0, 1.0 - ci * ci))
    if s >= 1.0:
        return 1.0
    ct = np.sqrt(1.0 - s * s)
    rs = (n1 * ci - n2 * ct) / (n1 * ci + n2 * ct)
    rp = (n1 * ct - n2 * ci) / (n1 * ct + n2 * ci)
    return 0.5 * (rs * rs + rp * rp)


@njit(cache=True)
def simule(nphoton, mus, n_in, Lmax, mua_flu, drho_f, dz_f, nrho_f, nz_f,
           rho_d, drho_d, x0, dx_j, nx_j, dz_j, nz_j, mua_jac, seed):
    np.random.seed(seed)
    out_rho = np.empty(nphoton)
    out_L = np.empty(nphoton)
    nout = 0
    flu = np.zeros((nrho_f, nz_f))
    jac = np.zeros((nx_j, nz_j))
    jac_w = 0.0
    nbuf = 200000
    bx = np.empty(nbuf); by = np.empty(nbuf); bz = np.empty(nbuf)
    for ip in range(nphoton):
        x = 0.0; y = 0.0; z = 0.0
        ux = 0.0; uy = 0.0; uz = 1.0
        L = 0.0
        nb = 1
        bx[0] = 0.0; by[0] = 0.0; bz[0] = 0.0
        while True:
            s = -np.log(np.random.random() + 1e-300) / mus
            sortie = False
            while True:
                zn = z + s * uz
                if zn >= 0.0:
                    t = s
                else:
                    t = z / (-uz)
                # tally de fluence le long du segment (sous-pas de dz_f/2)
                m = int(t / (0.5 * dz_f)) + 1
                h = t / m
                for k in range(m):
                    xm = x + (k + 0.5) * h * ux
                    ym = y + (k + 0.5) * h * uy
                    zm = z + (k + 0.5) * h * uz
                    ir = int(np.sqrt(xm * xm + ym * ym) / drho_f)
                    iz = int(zm / dz_f)
                    if ir < nrho_f and iz < nz_f:
                        flu[ir, iz] += h * np.exp(-mua_flu * (L + (k + 0.5) * h))
                x += t * ux; y += t * uy; z += t * uz
                L += t
                if nb < nbuf:
                    bx[nb] = x; by[nb] = y; bz[nb] = z
                    nb += 1
                if zn >= 0.0:
                    break
                z = 0.0
                # photon à la surface : Fresnel
                if np.random.random() < _fresnel(-uz, n_in, 1.0):
                    uz = -uz
                    s = s - t
                    continue
                sortie = True
                break
            if sortie:
                rho = np.sqrt(x * x + y * y)
                out_rho[nout] = rho
                out_L[nout] = L
                nout += 1
                # sensibilité : photons sortis dans l'anneau du détecteur
                if abs(rho - rho_d) < 0.5 * drho_d and nb < nbuf:
                    w = np.exp(-mua_jac * L)
                    jac_w += w
                    c = x / rho; sn = y / rho
                    for k in range(1, nb):
                        xa = c * bx[k-1] + sn * by[k-1]
                        ya = -sn * bx[k-1] + c * by[k-1]
                        xb = c * bx[k] + sn * by[k]
                        yb = -sn * bx[k] + c * by[k]
                        za = bz[k-1]; zb = bz[k]
                        seg = np.sqrt((xb-xa)**2 + (yb-ya)**2 + (zb-za)**2)
                        mm = int(seg / (0.25 * dx_j)) + 1
                        hh = seg / mm
                        for q in range(mm):
                            f = (q + 0.5) / mm
                            ym = ya + f * (yb - ya)
                            if abs(ym) < 0.5 * dx_j:
                                ix = int((xa + f * (xb - xa) - x0) / dx_j)
                                iz = int((za + f * (zb - za)) / dz_j)
                                if 0 <= ix < nx_j and 0 <= iz < nz_j:
                                    jac[ix, iz] += w * hh
                break
            if L > Lmax:
                break
            # diffusion isotrope
            ct = 2.0 * np.random.random() - 1.0
            st = np.sqrt(1.0 - ct * ct)
            ph = 2.0 * np.pi * np.random.random()
            ux = st * np.cos(ph); uy = st * np.sin(ph); uz = ct
    return out_rho[:nout], out_L[:nout], flu, jac, jac_w
