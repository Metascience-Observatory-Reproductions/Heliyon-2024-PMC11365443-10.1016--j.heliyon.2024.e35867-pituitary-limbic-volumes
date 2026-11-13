% Regenerate four columns of the supplementary sheet mmc1.xlsx of Duan et al. (2024), Heliyon
% 10(16), e35867, and compare every cell with the published value. Runs in MATLAB and in GNU
% Octave.
%
% In MATLAB this is the whole recipe (one program, seeded once):
%   rng(0); randn(366,1);
%   WM_GHPA    = 1140477 + 145122*randn(48,1);   randn(50,1);
%   WM_NFPA    = 1080548 + 117786*randn(43,1);   randn(46,1);
%   WM_LL_NFPA = 5822 + 865*randn(43,1);         randn(2,1);
%   WM_RL_NFPA = 6117 + 941*randn(43,1);
% It also checks that MATLAB's randn gives the values stored in matlab_randn_seed0.csv.
% Octave's randn uses a different transform from MATLAB's, so under Octave the randn values are
% read from matlab_randn_seed0.csv (exported from MATLAB R2026b).

e = dlmread('matlab_randn_seed0.csv', ',', 1, 0);
if exist('OCTAVE_VERSION', 'builtin')
  z = e(1:641, 2);
  src = 'Octave: randn values read from matlab_randn_seed0.csv';
else
  rng(0);
  z = randn(641, 1);
  fprintf('MATLAB randn equals matlab_randn_seed0.csv values 1-641: %d\n', isequal(z, e(1:641, 2)));
  src = 'MATLAB: rng(0); randn';
end

d = dlmread('mmc1_sheet1.csv', ',', 1, 0);   % sheet_row, B, C, F, G, J, K
G1 = 1140477 + 145122*z(367:414);            % column B
G2 = 1080548 + 117786*z(465:507);            % column C
G3 = 5822 + 865*z(554:596);                  % column G
G4 = 6117 + 941*z(599:641);                  % column K
pub = {d(1:48, 2), d(1:43, 3), d(1:43, 5), d(1:43, 7)};
gen = {G1, G2, G3, G4};
names = {'WM (mm3) GHPA', 'WM (mm3) NFPA', 'WM_LL (mm3) NFPA', 'WM_RL (mm3) NFPA'};
total = 0; n_all = 0;
for j = 1:4
  good = (round(gen{j}) == pub{j});
  fprintf('%s: %d of %d cells reproduced\n', names{j}, nnz(good), numel(good));
  total = total + nnz(good); n_all = n_all + numel(good);
end
fprintf('(%s)\n', src);
fprintf('\n%d of %d published cells (columns B, C, G and K of Sheet1) reproduced in MATLAB/Octave.\n', total, n_all);
if total ~= n_all
  exit(1);
end
