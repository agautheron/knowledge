function mu_p = photons_par_pixel(E, A_pix, t_exp, lambda)
% PHOTONS_PAR_PIXEL  Nombre moyen de photons reçus par pixel.
%
%   mu_p = photons_par_pixel(E, A_pix, t_exp, lambda)
%   E en W/m^2, A_pix en m^2, t_exp en s, lambda en m.
h = 6.626e-34; c = 2.998e8;
mu_p = E .* A_pix .* t_exp .* lambda / (h * c);
end
