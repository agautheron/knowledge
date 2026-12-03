% Molar extinction coefficients (cm^-1 M^-1, base 10), Prahl / OMLC
wavelengths = [750, 850];
eps_HbO2 = [518.0; 1058.0];
eps_Hb = [1405.24; 691.32];

% Measured absorption coefficients (cm^-1)
mu_a = [0.1124; 0.1293];

% Linear system mu_a = ln(10) * E * [HbO2; Hb]
E = log(10) * [eps_HbO2, eps_Hb];
c = E \ mu_a;
c_HbO2 = c(1); c_Hb = c(2);

HbT = c_HbO2 + c_Hb;
StO2 = c_HbO2 / HbT;
fprintf('[HbO2] = %.1f uM, [Hb] = %.1f uM\n', 1e6*c_HbO2, 1e6*c_Hb);
fprintf('HbT = %.1f uM, StO2 = %.1f %%\n', 1e6*HbT, 100*StO2);
fprintf('Condition number: %.1f\n', cond(E));
