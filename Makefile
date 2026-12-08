SPHINXOPTS    ?=
SPHINXBUILD   ?= sphinx-build
SOURCEDIR     = .
BUILDDIR      = _build

KATEX := https://github.com/KaTeX/KaTeX/releases/download
KATEX_VERSION := v0.16.9

.PHONY: all html slides gettext clean

all: html

_static/katex/katex.min.js:
	[ ! -d _static/katex ] & mkdir -p _static/katex
	curl -L $(KATEX)/$(KATEX_VERSION)/katex.tar.gz | tar -x -z -C _static/

#-------------------------------------------------------------------------------

BLOCH_IMAGES = old/bloch/saturation_recovery.png

$(BLOCH_IMAGES): old/bloch/saturation_recovery.py simulator.py style.py
	PYTHONPATH="$(PWD)":$(PYTHONPATH) python3 $<

#-------------------------------------------------------------------------------

SPECTRO_IMAGES = $(addprefix old/spectroscopy/, \
	Cr_no_dwell_time.png Cr.png Cr3.png ppm.png apodization.png \
	frequency_shift.png rephase.png)

$(SPECTRO_IMAGES) &: old/spectroscopy/spectroscopy.py old/spectroscopy/utils.py \
			old/spectroscopy/Cr.RAW old/spectroscopy/Cr3.RAW old/spectroscopy/Lac.RAW
	cd old/spectroscopy; python3 spectroscopy.py

#-------------------------------------------------------------------------------

SPATIAL_ENCODING_1D_IMAGES = $(addprefix old/spatial_encoding/,\
	object_1d.png signal_1d.png image_1d.png image_1d_T2.png \
	image_1d_aliased.png signal_1d_long_dwell_time.png \
	image_1d_long_dwell_time.png)

$(SPATIAL_ENCODING_1D_IMAGES) \
		&: old/spatial_encoding/spatial_encoding_1d.py simulator.py style.py
	PYTHONPATH="$(PWD)":$(PYTHONPATH) python3 $<

#-------------------------------------------------------------------------------

SPATIAL_ENCODING_2D_IMAGES = $(addprefix old/spatial_encoding/,\
	object_2d.png trajectory_zig_zag.png signal_zig_zag.png image_zig_zag.png \
	signal_zig_zag_long_dwell_time.png image_zig_zag_long_dwell_time.png)
$(SPATIAL_ENCODING_2D_IMAGES) \
		&: old/spatial_encoding/spatial_encoding_zig_zag.py simulator.py style.py
	PYTHONPATH="$(PWD)":$(PYTHONPATH) python3 $<

#-------------------------------------------------------------------------------

QUANTIFICATION_IMAGES = $(addprefix old/quantification/,\
	quantification_T1_BM.png quantification_T1_BM_noisy.png \
	quantification_T1_fit.png quantification_T1_monte_carlo.png)

$(QUANTIFICATION_IMAGES) &: old/quantification/quantification_T1.py style.py
	PYTHONPATH="$(PWD)":$(PYTHONPATH) python3 $<

#-------------------------------------------------------------------------------

BO_FIG = biomedical_optics/figures
BO_DEPS = style.py $(BO_FIG)/hemoglobin.py \
	$(BO_FIG)/data/prahl_hemoglobin.csv $(BO_FIG)/data/hale_querry_water.csv
BO_RUN = PYTHONPATH="$(PWD)":"$(PWD)/$(BO_FIG)":$(PYTHONPATH) python3

BO_CM01_IMAGES = $(addprefix $(BO_FIG)/, \
	cm01_attenuation.png cm01_fresnel.png cm01_therapeutic_window.png \
	cm01_interactions.png)
$(BO_CM01_IMAGES) &: $(BO_FIG)/cm01_figures.py $(BO_DEPS)
	$(BO_RUN) $<

BO_CM02_IMAGES = $(addprefix $(BO_FIG)/, \
	cm02_beer_lambert.png cm02_hemoglobin_spectra.png cm02_blood_saturation.png \
	cm02_blood_spectra.png cm02_tissue_absorption.png cm02_ppg.png \
	cm02_ratio_calibration.png cm02_pulse_oximeter.png td1_wavelengths.png)
$(BO_CM02_IMAGES) &: $(BO_FIG)/cm02_figures.py $(BO_DEPS)
	$(BO_RUN) $<

BO_CM03_IMAGES = $(addprefix $(BO_FIG)/, \
	cm03_henyey_greenstein.png cm03_mie_size.png cm03_mie_spectra.png \
	cm03_power_law.png cm03_mie_phase.png cm03_scattering_regimes.png \
	cm03_direction_memory.png)
$(BO_CM03_IMAGES) &: $(BO_FIG)/cm03_figures.py $(BO_DEPS)
	$(BO_RUN) $<

BO_CM04_IMAGES = $(addprefix $(BO_FIG)/, \
	cm04_rte_balance.png cm04_fluence_infinite.png cm04_dipole.png \
	cm04_reflectance.png cm04_tpsf.png)
$(BO_CM04_IMAGES) &: $(BO_FIG)/cm04_figures.py $(BO_FIG)/mc.py style.py
	$(BO_RUN) $<

BO_CM05_IMAGES = $(addprefix $(BO_FIG)/, cm05_flowchart.png cm05_sampling.png)
$(BO_CM05_IMAGES) &: $(BO_FIG)/cm05_figures.py $(BO_FIG)/mc.py style.py
	$(BO_RUN) $<

BO_MC_IMAGES = $(addprefix $(BO_FIG)/, \
	cm04_da_vs_mc.png cm05_fluence_map.png cm05_noise.png cm05_paths.png)
$(BO_MC_IMAGES) &: $(BO_FIG)/mc_figures.py $(BO_FIG)/mc.py style.py
	$(BO_RUN) $<

BO_CM02_PATHS = $(BO_FIG)/cm02_photon_paths.png
$(BO_CM02_PATHS): $(BO_FIG)/cm02_photon_paths.py style.py
	$(BO_RUN) $<

BIOMEDICAL_OPTICS_IMAGES = $(BO_CM01_IMAGES) $(BO_CM02_IMAGES) $(BO_CM02_PATHS) \
	$(BO_CM03_IMAGES) $(BO_CM04_IMAGES) $(BO_CM05_IMAGES) $(BO_MC_IMAGES)

#-------------------------------------------------------------------------------

CI_FIG = capteurs_instrumentation/figures
CAPTEURS_IMAGES = $(addprefix $(CI_FIG)/, \
	td1_montage.png td2_pont.png td3_pont.png td4_sauty.png td5_montage.png \
	tp1_diviseur.png tp2_pont.png tp3_linearisation.png tp4_compensation.png \
	tp5_autoechauffement.png tp_ohm_2fils.png tp_ohm_4fils.png)
$(CAPTEURS_IMAGES) &: $(CI_FIG)/circuits.py
	python3 $<

EN_FIG = electronique_numerique/figures
ELECTRONIQUE_IMAGES = $(addprefix $(EN_FIG)/, \
	tp1_entree.png tp2_bascule_rs.png tp2_maitre_esclave.png tp4_cna_r2r.png)
$(ELECTRONIQUE_IMAGES) &: $(EN_FIG)/schemas.py
	python3 $<

TS_FIG = traitement_signal/figures
SIGNAL_IMAGES = $(addprefix $(TS_FIG)/, \
	examen1_s1.png examen1_s2_s3.png examen2_s1.png examen2_s2_s3.png)
$(SIGNAL_IMAGES) &: $(TS_FIG)/spectres.py style.py
	PYTHONPATH="$(PWD)":$(PYTHONPATH) python3 $<

LS_FIG = light_scattering/figures
LIGHT_SCATTERING_IMAGES = $(addprefix $(LS_FIG)/, \
	ls_phase_functions.png ls_internal_reflections.png ls_monte_carlo_pi.png)
$(LIGHT_SCATTERING_IMAGES) &: $(LS_FIG)/figures.py style.py
	PYTHONPATH="$(PWD)":$(PYTHONPATH) python3 $<

SA_FIG = signaux_aleatoires/figures
SIGNAUX_ALEATOIRES_IMAGES = $(addprefix $(SA_FIG)/, \
	sa_morphologie.png sa_realisations.png sa_phase_aleatoire.png \
	sa_gaussienne.png sa_bruits_colores.png sa_biais_variance.png \
	sa_estimateurs_dsp.png sa_filtre_adapte.png)
$(SIGNAUX_ALEATOIRES_IMAGES) &: $(SA_FIG)/figures.py style.py
	PYTHONPATH="$(PWD)":$(PYTHONPATH) python3 $<

SF_FIG = synthese_filtres/figures
SYNTHESE_FILTRES_IMAGES = $(addprefix $(SF_FIG)/, \
	sf_fenetres.png sf_passe_bas_fenetre.png sf_remez.png sf_familles.png \
	sf_bilineaire.png)
$(SYNTHESE_FILTRES_IMAGES) &: $(SF_FIG)/figures.py style.py
	PYTHONPATH="$(PWD)":$(PYTHONPATH) python3 $<

OE_FIG = opto_electronique/figures
OPTO_IMAGES = $(addprefix $(OE_FIG)/, \
	oe_gap_lambda.png oe_sensibilite.png oe_spectre_solaire.png)
$(OPTO_IMAGES) &: $(OE_FIG)/figures.py style.py
	PYTHONPATH="$(PWD)":$(PYTHONPATH) python3 $<

DC_FIG = detection_contours/figures
DETECTION_IMAGES = $(addprefix $(DC_FIG)/, \
	dc_canny.png dc_hough_principe.png dc_hough_exemple.png \
	dc_hough_cercles.png)
$(DETECTION_IMAGES) &: $(DC_FIG)/figures.py style.py
	PYTHONPATH="$(PWD)":$(PYTHONPATH) python3 $<

R3D_FIG = reconstruction_3d/figures
RECO3D_IMAGES = $(addprefix $(R3D_FIG)/, \
	r3d_ransac.png r3d_stereo_rectifiee.png)
$(RECO3D_IMAGES) &: $(R3D_FIG)/figures.py style.py
	PYTHONPATH="$(PWD)":$(PYTHONPATH) python3 $<

DMO_FIG = dm_optique/figures
DM_OPTIQUE_IMAGES = $(addprefix $(DMO_FIG)/, \
	dmo_corps_noir.png dmo_refraction.png dmo_lentille.png \
	dmo_polarisation.png dmo_fresnel.png dmo_young.png dmo_n_fentes.png \
	dmo_coherence.png dmo_spectre_cannele.png dmo_diffraction.png \
	dmo_rayleigh.png dmo_niveaux.png dmo_modes_laser.png \
	dmo_verrouillage.png dmo_gaussien.png dmo_michelson.png \
	dmo_td1_prisme.png dmo_td1_lentilles.png)
$(DM_OPTIQUE_IMAGES) &: $(DMO_FIG)/figures.py style.py
	PYTHONPATH="$(PWD)":$(PYTHONPATH) python3 $<

RAD_FIG = radiometrie/figures
RADIOMETRIE_IMAGES = $(addprefix $(RAD_FIG)/, \
	rad_angles.png rad_angle_solide_spherique.png rad_cone.png \
	rad_etendue.png rad_etendue_optique.png rad_grandeurs.png \
	rad_luminance.png rad_spectral.png rad_conservation.png \
	rad_inverse_carre.png rad_disque.png rad_camera.png \
	rad_facteur_forme.png rad_lambert.png rad_lambert_integrale.png \
	rad_planck.png rad_emissivite.png rad_soleil.png \
	rad_brdf_geometrie.png rad_brdf_types.png rad_fresnel.png \
	rad_sphere_integrante.png rad_vlambda.png rad_efficacite.png \
	rad_responsivite.png rad_snr.png rad_chaine.png \
	rad_etalonnage.png)
$(RADIOMETRIE_IMAGES) &: $(RAD_FIG)/figures.py style.py
	PYTHONPATH="$(PWD)":$(PYTHONPATH) python3 $<

BRU_FIG = bruit_acquisition/figures
BRUIT_IMAGES = $(addprefix $(BRU_FIG)/, \
	bru_modele.png bru_poisson.png bru_temporel_spatial.png bru_snr.png \
	bru_quantification.png bru_ptc.png bru_obscurite.png bru_scmos.png \
	bru_spectre_spatial.png bru_tia_schema.png bru_tia_psd.png \
	bru_allan.png bru_gain.png bru_comptage.png bru_spectro.png \
	bru_montage.png)
$(BRUIT_IMAGES) &: $(BRU_FIG)/figures.py style.py
	PYTHONPATH="$(PWD)":$(PYTHONPATH) python3 $<

# donnees.json est produit par calculs.py (redbirdpy + numba, ~10 min),
# qui n'est pas lancé par make.
MR_FIG = mcx_redbird/figures
MCXRB_IMAGES = $(addprefix $(MR_FIG)/, \
	mr_modeles.png mr_grille.png mr_detecteurs.png mr_ordre.png \
	mr_cw_profondeur.png mr_cw_profil.png mr_reflectance.png \
	mr_tpsf.png mr_fd.png mr_jacobien.png)
$(MCXRB_IMAGES) &: $(MR_FIG)/figures.py $(MR_FIG)/donnees.json style.py
	PYTHONPATH="$(PWD)":$(PYTHONPATH) python3 $<

MOP_FIG = modes_operatoires/figures
MOP_SCRIPTS = modes_operatoires/scripts
MOP_IMAGES = $(addprefix $(MOP_FIG)/, \
	mop_montage_spectro.png mop_spectre_hgar.png mop_residus.png \
	mop_resolution.png mop_montage_laser.png mop_courbe_pi.png \
	mop_stabilite.png)
$(MOP_IMAGES) &: $(MOP_FIG)/figures.py $(MOP_SCRIPTS)/calib_spectrale.py \
		$(MOP_SCRIPTS)/puissance_laser.py style.py
	PYTHONPATH="$(PWD)":$(PYTHONPATH) python3 $<

#-------------------------------------------------------------------------------

IMAGES = \
	$(BLOCH_IMAGES) \
	$(SPECTRO_IMAGES) \
	$(SPATIAL_ENCODING_1D_IMAGES) \
	$(SPATIAL_ENCODING_2D_IMAGES) \
	$(QUANTIFICATION_IMAGES) \
	$(BIOMEDICAL_OPTICS_IMAGES) \
	$(CAPTEURS_IMAGES) \
	$(ELECTRONIQUE_IMAGES) \
	$(SIGNAL_IMAGES) \
	$(LIGHT_SCATTERING_IMAGES) \
	$(SIGNAUX_ALEATOIRES_IMAGES) \
	$(SYNTHESE_FILTRES_IMAGES) \
	$(OPTO_IMAGES) \
	$(DETECTION_IMAGES) \
	$(RECO3D_IMAGES) \
	$(DM_OPTIQUE_IMAGES) \
	$(RADIOMETRIE_IMAGES) \
	$(BRUIT_IMAGES) \
	$(MCXRB_IMAGES) \
	$(MOP_IMAGES)

# Le site est construit deux fois : français à la racine de $(BUILDDIR),
# anglais dans $(BUILDDIR)/en (traductions dans locales/).
define copy_extra
	cp simulator.py Simulator.m "$(1)"
	mkdir -p "$(1)"/bloch
	cp old/bloch/saturation_recovery.py old/bloch/saturation_recovery.m \
		"$(1)"/bloch
	mkdir -p "$(1)"/spatial_encoding
	cp \
		old/spatial_encoding/spatial_encoding_1d.py \
		old/spatial_encoding/spatial_encoding_1d.m \
		old/spatial_encoding/spatial_encoding_zig_zag.py \
		old/spatial_encoding/spatial_encoding_zig_zag.m \
		"$(1)"/spatial_encoding
	mkdir -p "$(1)"/spectroscopy
	cp old/spectroscopy/utils.py old/spectroscopy/read_LCMRAW.m \
		old/spectroscopy/spectroscopy.py old/spectroscopy/spectroscopy.m \
		old/spectroscopy/Cr.RAW \
		old/spectroscopy/Cr3.RAW old/spectroscopy/Lac.RAW "$(1)"/spectroscopy
	mkdir -p "$(1)"/quantification
	cp old/quantification/quantification_T1.py "$(1)"/quantification
endef

html: Makefile _static/katex/katex.min.js $(IMAGES)
	SPHINX_LANGUAGE=fr $(SPHINXBUILD) -b html -d "$(BUILDDIR)/.doctrees/fr" \
		"$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)
	$(call copy_extra,$(BUILDDIR))
	SPHINX_LANGUAGE=en $(SPHINXBUILD) -b html -d "$(BUILDDIR)/.doctrees/en" \
		"$(SOURCEDIR)" "$(BUILDDIR)/en" $(SPHINXOPTS) $(O)
	$(call copy_extra,$(BUILDDIR)/en)

# Slides Slidev du cours Biomedical Optics (CM1–CM5), à lancer après html :
# nécessite Node.js >= 20. Les decks sont construits dans
# $(BUILDDIR)/biomedical_optics/slides puis copiés pour le site anglais,
# afin que les liens relatifs vers les notes de cours restent valides.
BO_SLIDES = biomedical_optics/slides
slides: $(BIOMEDICAL_OPTICS_IMAGES)
	cd $(BO_SLIDES) && npm ci --no-audit --no-fund \
		&& node build.mjs "$(abspath $(BUILDDIR))/biomedical_optics/slides"
	rm -rf "$(BUILDDIR)/en/biomedical_optics/slides"
	mkdir -p "$(BUILDDIR)/en/biomedical_optics"
	cp -r "$(BUILDDIR)/biomedical_optics/slides" "$(BUILDDIR)/en/biomedical_optics/"

# Mise à jour des catalogues de traduction après modification des sources
gettext: Makefile
	$(SPHINXBUILD) -b gettext "$(SOURCEDIR)" "$(BUILDDIR)/gettext" $(SPHINXOPTS) $(O)
	python3 locales/update.py "$(BUILDDIR)/gettext"

clean: Makefile
	@$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)
