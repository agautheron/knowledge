function [dsnu, prnu] = non_uniformites(pile_obscurite, pile_eclairee)
% NON_UNIFORMITES  DSNU (DN) et PRNU (sans unité) à partir de piles d'images.
%
%   [dsnu, prnu] = non_uniformites(pile_obscurite, pile_eclairee)
%   Les piles sont de taille ny x nx x N (N images successives).
%
%   La moyenne temporelle de N images réduit le bruit temporel d'un facteur
%   N ; on retire sa contribution résiduelle de la variance spatiale.
d = double(pile_obscurite);
e = double(pile_eclairee);
N = size(d, 3);
md = mean(d, 3);
me = mean(e, 3);
vt_d = mean(reshape(var(d, 0, 3), [], 1));
vt_e = mean(reshape(var(e, 0, 3), [], 1));
s2_d = var(md(:), 1) - vt_d / N;
diff = me - md;
s2_e = var(diff(:), 1) - (vt_e + vt_d) / N;
dsnu = sqrt(max(s2_d, 0));
prnu = sqrt(max(s2_e - s2_d, 0)) / mean(diff(:));
fprintf('DSNU = %.3g DN, PRNU = %.3g %%\n', dsnu, 100 * prnu);
end
