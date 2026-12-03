"""TP3 : analyse des résultats MCX Cloud (fichiers .jnii).

Usage :
    python tp3_analysis.py homogeneous tp3_homogeneous.jnii
    python tp3_analysis.py vessel tp3_skinvessel_532nm.jnii
    python tp3_analysis.py inclusion tp3_reference.jnii tp3_inclusion.jnii

Dépendances : numpy, matplotlib, jdata (pip install jdata).
"""
import sys
import numpy as np
import matplotlib.pyplot as plt
import jdata as jd


def load_volume(path):
    """Lit un fichier .jnii de MCX et renvoie le volume 3D [x, y, z].

    MCX enregistre un tableau (Nx, Ny, Nz, Nt, Nsrc) ; on somme sur les
    fenêtres temporelles et on retire les dimensions de taille 1.
    """
    data = np.asarray(jd.load(path)["NIFTIData"], dtype=float)
    data = data.reshape(data.shape[:3] + (-1,))
    return data.sum(axis=3)


def homogeneous(path, voxel=0.5):
    """Partie 1 : profil de fluence en profondeur, ajustement de mu_eff."""
    phi = load_volume(path)
    nx, ny, nz = phi.shape
    cx, cy = slice(nx // 2 - 10, nx // 2 + 10), slice(ny // 2 - 10, ny // 2 + 10)
    profile = phi[cx, cy, :].mean(axis=(0, 1))
    z = (np.arange(nz) + 0.5) * voxel                    # mm, centre des voxels

    fit = (z > 10) & (z < 40)
    slope, intercept = np.polyfit(z[fit], np.log(profile[fit]), 1)
    print(f"mu_eff mesuré : {-slope:.4f} mm^-1, "
          f"profondeur de pénétration : {-1 / slope:.2f} mm")

    fig, ax = plt.subplots()
    ax.semilogy(z, profile, label="MCX")
    ax.semilogy(z[fit], np.exp(intercept + slope * z[fit]), "--",
                label=f"fit, $\\mu_{{eff}}$ = {-slope:.3f} mm$^{{-1}}$")
    ax.set_xlabel("Depth z (mm)")
    ax.set_ylabel("Fluence (a.u.)")
    ax.legend()
    plt.show()
    return -slope


def vessel(path, voxel=0.005):
    """Partie 2 : coupe y-z au milieu du vaisseau et profil sur l'axe."""
    vol = load_volume(path)
    nx, ny, nz = vol.shape
    cut = vol[nx // 2, :, :].T                           # axes (z, y)
    extent = [0, ny * voxel, nz * voxel, 0]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    im = ax1.imshow(np.log10(cut + cut[cut > 0].min()), extent=extent,
                    cmap="inferno")
    ax1.add_patch(plt.Circle((100.5 * voxel, 100.5 * voxel), 20 * voxel,
                             fill=False, color="c", lw=0.8))
    ax1.set_xlabel("y (mm)")
    ax1.set_ylabel("z (mm)")
    fig.colorbar(im, ax=ax1, label="log10 (output)")

    z = (np.arange(nz) + 0.5) * voxel
    ax2.semilogy(z, vol[nx // 2, ny // 2, :])
    for zb in (20 * voxel, 32 * voxel, 80.5 * voxel, 120.5 * voxel):
        ax2.axvline(zb, color="0.6", lw=0.6, ls=":")
    ax2.set_xlabel("z (mm)")
    ax2.set_ylabel("Output on the axis (a.u.)")
    plt.tight_layout()
    plt.show()


def inclusion(path_ref, path_incl, voxel=0.5, source_x=40.5):
    """Partie 3 : contraste de la fluence en surface dû à l'inclusion."""
    ref = load_volume(path_ref)
    inc = load_volume(path_incl)
    nx, ny, _ = ref.shape
    surf_ref = ref[:, ny // 2, 0]
    surf_inc = inc[:, ny // 2, 0]
    rho = (np.arange(nx) + 0.5 - source_x) * voxel       # distance à la source
    keep = (rho > 5) & (rho < 38)
    contrast = 1 - surf_inc[keep] / surf_ref[keep]
    print(f"contraste maximal : {100 * contrast.max():.1f} % "
          f"à rho = {rho[keep][contrast.argmax()]:.1f} mm")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    ax1.semilogy(rho[keep], surf_ref[keep], label="reference")
    ax1.semilogy(rho[keep], surf_inc[keep], label="with inclusion")
    ax1.set_xlabel("Source-detector distance (mm)")
    ax1.set_ylabel("Surface fluence (a.u.)")
    ax1.legend()
    ax2.plot(rho[keep], 100 * contrast)
    ax2.set_xlabel("Source-detector distance (mm)")
    ax2.set_ylabel("Contrast (%)")
    plt.tight_layout()
    plt.show()
    return contrast


if __name__ == "__main__":
    part, files = sys.argv[1], sys.argv[2:]
    {"homogeneous": homogeneous, "vessel": vessel,
     "inclusion": inclusion}[part](*files)
