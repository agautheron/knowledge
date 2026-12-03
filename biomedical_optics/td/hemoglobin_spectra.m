% Load and plot the absorption spectra of oxy- and deoxyhemoglobin.
% Needs prahl_hemoglobin.csv (molar extinction coefficients compiled by
% S. Prahl, OMLC) in the current folder.

data = readmatrix('prahl_hemoglobin.csv', 'NumHeaderLines', 6);
wavelength = data(:, 1);                      % nm
eps_HbO2 = data(:, 2); eps_Hb = data(:, 3);   % cm^-1 M^-1, decimal logarithm

% Absorption coefficient of whole blood (150 g/L of hemoglobin)
c_Hb_tot = 150 / 64500;                       % mol/L
mua_blood = @(S) log(10) * c_Hb_tot * (S * eps_HbO2 + (1 - S) * eps_Hb);

figure;
subplot(1, 2, 1);
semilogy(wavelength, eps_HbO2, 'r', wavelength, eps_Hb, 'b');
xlabel('Wavelength (nm)'); ylabel('\epsilon (cm^{-1} M^{-1})');
legend('HbO_2', 'Hb');
subplot(1, 2, 2);
hold on;
for S = [0, 0.5, 0.75, 1]
    plot(wavelength, mua_blood(S), 'DisplayName', sprintf('S = %.0f %%', 100*S));
end
set(gca, 'YScale', 'log');
xlim([600 1000]); ylim([1 50]);
xlabel('Wavelength (nm)'); ylabel('\mu_a of whole blood (cm^{-1})');
legend show;

% Value at a given wavelength (linear interpolation)
fprintf('eps_HbO2(660 nm) = %.1f\n', interp1(wavelength, eps_HbO2, 660));
fprintf('eps_Hb(660 nm)   = %.1f\n', interp1(wavelength, eps_Hb, 660));
