# Class 12 Chemistry Crash Course 2027 — content. Numericals verified in verify.py.
# Each chapter: formulas [(head, body)], tricks [..], solved [dict(q, m, steps=[(text, mark)], ans)], practice [(q, ans)]
CH = []

CH.append(dict(n=1, name='Solutions', unit='Physical · 7 marks', formulas=[
 ('Concentration terms', r'Molarity $M=\dfrac{n_B}{V(L)}$ · Molality $m=\dfrac{n_B}{W_A(kg)}$ · Mole fraction $x_A=\dfrac{n_A}{n_A+n_B}$ · ppm $=\dfrac{w_B}{w_{total}}\times10^6$'),
 ("Henry's law", r'$p=K_H\,x$ — higher $K_H$ ⇒ lower solubility of the gas. Solubility of gases falls as temperature rises.'),
 ("Raoult's law", r'$p_A=p_A^0x_A$, $p_{total}=p_A^0x_A+p_B^0x_B$; for non-volatile solute: $\dfrac{p^0-p}{p^0}=x_B$'),
 ('Ideal vs non-ideal', r'Ideal: $\Delta_{mix}H=0,\ \Delta_{mix}V=0$. +ve deviation: A–B attraction weaker (ethanol + acetone), min-boiling azeotrope. −ve deviation: A–B stronger (phenol + aniline, $\ce{CHCl3}$ + acetone), max-boiling azeotrope.'),
 ('Elevation in boiling point', r'$\Delta T_b=i\,K_b\,m$ · $M_B=\dfrac{K_b\,w_B\times1000}{\Delta T_b\,w_A}$'),
 ('Depression in freezing point', r'$\Delta T_f=i\,K_f\,m$ · $M_B=\dfrac{K_f\,w_B\times1000}{\Delta T_f\,w_A}$'),
 ('Osmotic pressure', r"$\pi=i\,CRT=\dfrac{i\,n_BRT}{V}$ — best for macromolecules (proteins, polymers). Isotonic: same $\pi$ (0.9% NaCl = blood)."),
 ("van't Hoff factor", r'$i=\dfrac{\text{observed colligative property}}{\text{calculated}}$ · dissociation $\alpha=\dfrac{i-1}{n-1}$ · association $i=1-\alpha+\dfrac{\alpha}{n}$'),
], tricks=['Lowest freezing point / highest boiling point ⇒ pick the largest i × m (CaCl₂ i = 3 beats KCl i = 2 beats glucose i = 1).',
 'Numerical me pehle i decide karo (dissociation > 1, association/dimer < 1), phir formula. Units: Kb in K kg mol⁻¹, mass of solvent in grams × 1000.',
 'Reverse osmosis: apply pressure more than π on the solution side — used for desalination.'],
solved=[
 dict(q=r'18 g of glucose ($M=180$) is dissolved in 1 kg water. At what temperature will the solution boil? ($K_b=0.52$ K kg mol$^{-1}$, b.p. of water 373.15 K)', m=2, steps=[
  (r'$m=\dfrac{18/180}{1}=0.1$ mol kg$^{-1}$', '½'), (r'$\Delta T_b=K_bm=0.52\times0.1=0.052$ K', '1'), (r'$T_b=373.15+0.052=373.202$ K', '½')], ans='373.202 K'),
 dict(q=r'Calculate the osmotic pressure of a solution of 1.0 g of a protein (molar mass 60,000 g mol$^{-1}$) in 100 mL at 27 °C. ($R=0.083$ L bar K$^{-1}$ mol$^{-1}$)', m=2, steps=[
  (r'$n=\dfrac{1}{60000}$ mol, $V=0.1$ L', '½'), (r'$\pi=\dfrac{nRT}{V}=\dfrac{1\times0.083\times300}{60000\times0.1}$', '1'), (r'$\pi=4.15\times10^{-3}$ bar', '½')], ans='4.15 × 10⁻³ bar'),
 dict(q=r'2 g of benzoic acid ($M=122$) in 25 g benzene shows $\Delta T_f=1.62$ K. $K_f=4.9$ K kg mol$^{-1}$. Find the percentage association if it forms dimers.', m=3, steps=[
  (r'$M_{obs}=\dfrac{K_fw_B\times1000}{\Delta T_f\,w_A}=\dfrac{4.9\times2\times1000}{1.62\times25}=241.98$', '1'),
  (r'$i=\dfrac{122}{241.98}=0.504$', '1'), (r'Dimer: $i=1-\dfrac{\alpha}{2}\Rightarrow\alpha=2(1-0.504)=0.992$ ⇒ 99.2% associated', '1')], ans='≈ 99.2%'),
 dict(q='Why does a mixture of phenol and aniline show negative deviation from Raoult\'s law?', m=2, steps=[
  ('Phenol (acidic O–H) and aniline (basic –NH₂) form strong intermolecular H-bonds, stronger than phenol–phenol and aniline–aniline.', '1'),
  ('So escaping tendency falls, vapour pressure is lower than expected, ΔmixH < 0 and boiling point rises (maximum-boiling azeotrope).', '1')], ans='A–B H-bonding is stronger ⇒ −ve deviation'),
],
practice=[
 ('Define azeotrope. Give one example of a minimum boiling azeotrope.', 'Constant-boiling mixture with same composition in liquid & vapour; 95% ethanol + water'),
 ('Why do aquatic animals feel more comfortable in cold water?', 'Gas solubility (O₂) is higher at low temperature (K_H falls)'),
 ('What is the van\'t Hoff factor of K₂SO₄ for complete dissociation?', 'i = 3'),
 ('Which has higher boiling point: 0.1 m NaCl or 0.1 m glucose?', '0.1 m NaCl (i = 2)'),
 ('Calculate the molality of 2.5 g ethanoic acid (M = 60) in 75 g benzene.', '0.556 mol kg⁻¹'),
 ('Why is osmotic pressure preferred for molar mass of proteins?', 'Measured at room temperature; large magnitude even for dilute solutions'),
 ('State Henry\'s law and give one application.', 'p = K_H x; CO₂ in soft drinks bottled under pressure'),
 ('A 5% (w/w) cane sugar solution freezes at 271 K. Find the freezing point of 5% glucose. (Water freezes at 273.15 K)', '≈ 269.07 K'),
]))

CH.append(dict(n=2, name='Electrochemistry', unit='Physical · 9 marks', formulas=[
 ('Cell notation & EMF', r'Anode (oxidation) | ion || ion | Cathode (reduction) · $E^\circ_{cell}=E^\circ_{cathode}-E^\circ_{anode}$'),
 ('Nernst equation', r'$E_{cell}=E^\circ_{cell}-\dfrac{0.059}{n}\log\dfrac{[\text{products}]}{[\text{reactants}]}$ at 298 K (solids taken as 1)'),
 ('Gibbs energy & K', r'$\Delta_rG^\circ=-nFE^\circ_{cell}$ · $E^\circ_{cell}=\dfrac{0.059}{n}\log K_c$ · $\Delta G^\circ=-2.303RT\log K_c$'),
 ('Conductance', r'$\kappa=G\times\dfrac{l}{A}=\dfrac{G^*}{R}$ (S cm$^{-1}$) · $\Lambda_m=\dfrac{\kappa\times1000}{M}$ (S cm$^2$ mol$^{-1}$)'),
 ('Kohlrausch', r'Strong electrolyte: $\Lambda_m=\Lambda_m^\circ-A\sqrt c$ · $\Lambda_m^\circ=\nu_+\lambda_+^\circ+\nu_-\lambda_-^\circ$ · weak: $\alpha=\dfrac{\Lambda_m}{\Lambda_m^\circ}$, $K_a=\dfrac{c\alpha^2}{1-\alpha}$'),
 ("Faraday's laws", r'$w=ZIt=\dfrac{M\,I\,t}{nF}$ · $1F=96500$ C mol$^{-1}$ = charge of 1 mol e$^-$'),
 ('Electrolysis products', r'Aq. NaCl: cathode $\ce{H2}$, anode $\ce{Cl2}$ (overpotential) · Aq. $\ce{CuSO4}$ (Pt): Cu at cathode, $\ce{O2}$ at anode · Aq. $\ce{CuCl2}$: Cu at cathode, $\ce{Cl2}$ at anode'),
 ('Batteries', r'Dry cell (Leclanché): Zn anode, $\ce{MnO2}$ + C cathode · Mercury cell: Zn–Hg / HgO, constant 1.35 V · Lead storage: $\ce{Pb + PbO2 + 2H2SO4 -> 2PbSO4 + 2H2O}$ (discharge) · $\ce{H2-O2}$ fuel cell: $\ce{2H2 + O2 -> 2H2O}$'),
], tricks=['"An Ox, Red Cat": ANode = OXidation, REDuction at CAThode. Higher E° = better oxidising agent = cathode.',
 'Nernst: write the balanced cell reaction FIRST, find n, then put [products]/[reactants] — metals and solids = 1.',
 'Metal with negative E° (below H) liberates H₂ from dilute acid.'],
solved=[
 dict(q=r'Calculate $E_{cell}$ for $\ce{Mg | Mg^{2+}(0.001 M) || Cu^{2+}(0.0001 M) | Cu}$. $E^\circ_{Mg^{2+}/Mg}=-2.37$ V, $E^\circ_{Cu^{2+}/Cu}=+0.34$ V.', m=3, steps=[
  (r'$E^\circ_{cell}=0.34-(-2.37)=2.71$ V; $\ce{Mg + Cu^{2+} -> Mg^{2+} + Cu}$, n = 2', '1'),
  (r'$E_{cell}=2.71-\dfrac{0.059}{2}\log\dfrac{10^{-3}}{10^{-4}}=2.71-0.0295$', '1½'), (r'$E_{cell}=2.68$ V', '½')], ans='2.68 V'),
 dict(q=r'Calculate $\Delta_rG^\circ$ and $\log K_c$ for $\ce{Zn + Cu^{2+} -> Zn^{2+} + Cu}$, $E^\circ_{cell}=1.1$ V.', m=3, steps=[
  (r'$\Delta_rG^\circ=-nFE^\circ=-2\times96500\times1.1=-212300$ J mol$^{-1}$', '1½'),
  (r'$\log K_c=\dfrac{nE^\circ}{0.059}=\dfrac{2\times1.1}{0.059}=37.29$', '1½')], ans='−212.3 kJ mol⁻¹; log K = 37.29'),
 dict(q=r'The conductivity of 0.001 M acetic acid is $4.95\times10^{-5}$ S cm$^{-1}$. If $\Lambda_m^\circ=390.5$ S cm$^2$ mol$^{-1}$, find $\alpha$.', m=2, steps=[
  (r'$\Lambda_m=\dfrac{\kappa\times1000}{M}=\dfrac{4.95\times10^{-5}\times1000}{0.001}=49.5$ S cm$^2$ mol$^{-1}$', '1'), (r'$\alpha=\dfrac{49.5}{390.5}=0.127$', '1')], ans='α = 0.127'),
 dict(q=r'How much charge is required to reduce 1 mol of $\ce{Cr2O7^{2-}}$ to $\ce{Cr^{3+}}$?', m=1, steps=[(r'Each Cr: +6 → +3, two Cr ⇒ 6 e$^-$ ⇒ $6F=5.79\times10^5$ C', '1')], ans='6 F'),
],
practice=[
 ('Why can\'t E° of a single electrode be measured?', 'Oxidation/reduction can\'t happen alone; measured only against SHE'),
 ('How does molar conductivity change with dilution for weak electrolytes? Why?', 'Increases steeply — degree of dissociation increases'),
 ('A current of 2 A is passed for 965 s through CuSO₄. Mass of Cu deposited? (Cu = 63.5)', '0.635 g'),
 ('Write the reaction at the anode during discharge of a lead storage battery.', 'Pb + SO₄²⁻ → PbSO₄ + 2e⁻'),
 ('What is the unit of molar conductivity?', 'S cm² mol⁻¹'),
 ('Why is the mercury cell better than the dry cell?', 'Constant voltage (1.35 V) throughout life — no ions in overall reaction'),
 ('Predict the products of electrolysis of aqueous NaCl.', 'Cathode H₂, anode Cl₂, NaOH remains in solution'),
 ('Calculate the emf of Ni | Ni²⁺ (0.01 M) || Ag⁺ (0.1 M) | Ag. E°: Ni = −0.25 V, Ag = +0.80 V.', 'E = 1.05 − (0.059/2) log(0.01/0.1²) = 1.05 V'),
]))

CH.append(dict(n=3, name='Chemical Kinetics', unit='Physical · 7 marks', formulas=[
 ('Rate', r'For $\ce{aA + bB -> cC}$: rate $=-\dfrac{1}{a}\dfrac{d[A]}{dt}=\dfrac{1}{c}\dfrac{d[C]}{dt}$ · rate law $=k[A]^x[B]^y$, order $=x+y$ (experimental)'),
 ('Molecularity vs order', r'Molecularity: number of species colliding in an elementary step (whole number, never 0). Order: experimental, can be 0 or fractional.'),
 ('Zero order', r'$[A]=[A]_0-kt$ · $t_{1/2}=\dfrac{[A]_0}{2k}$ · unit of k: mol L$^{-1}$ s$^{-1}$'),
 ('First order', r'$k=\dfrac{2.303}{t}\log\dfrac{[A]_0}{[A]}$ · $t_{1/2}=\dfrac{0.693}{k}$ (independent of $[A]_0$) · unit s$^{-1}$'),
 ('Gas phase first order', r'$\ce{A(g) -> B(g) + C(g)}$: $k=\dfrac{2.303}{t}\log\dfrac{p_i}{2p_i-p_t}$'),
 ('Units of k', r'$(\text{mol L}^{-1})^{1-n}\text{ s}^{-1}$ for order n'),
 ('Arrhenius', r'$k=Ae^{-E_a/RT}$ · $\log\dfrac{k_2}{k_1}=\dfrac{E_a}{2.303R}\left(\dfrac{1}{T_1}-\dfrac{1}{T_2}\right)$ · $e^{-E_a/RT}$ = fraction of molecules with energy ≥ $E_a$'),
 ('Pseudo first order', r'Hydrolysis of ester in excess water, inversion of cane sugar: order 1, molecularity 2.'),
], tricks=['Graphs: zero order [A] vs t straight line with negative slope; first order log[A] vs t straight line, slope = −k/2.303.',
 '99.9% completion = 10 half-lives for first order; 75% = 2 half-lives; 87.5% = 3.',
 'Catalyst lowers Ea, does not change ΔH or equilibrium constant.'],
solved=[
 dict(q=r'A first order reaction is 30% complete in 30 min. Calculate its half-life. ($\log 7=0.845$)', m=3, steps=[
  (r'$k=\dfrac{2.303}{30}\log\dfrac{100}{70}=\dfrac{2.303}{30}(1-0.845)$', '1½'), (r'$k=0.0119$ min$^{-1}$', '½'), (r'$t_{1/2}=\dfrac{0.693}{0.0119}=58.2$ min', '1')], ans='≈ 58 min'),
 dict(q=r'Rate constant doubles when T rises from 300 K to 310 K. Find $E_a$. ($R=8.314$, $\log2=0.3010$)', m=3, steps=[
  (r'$\log2=\dfrac{E_a}{2.303\times8.314}\left(\dfrac{310-300}{300\times310}\right)$', '1½'),
  (r'$E_a=\dfrac{0.3010\times2.303\times8.314\times93000}{10}=53598$ J mol$^{-1}$', '1½')], ans='≈ 53.6 kJ mol⁻¹'),
 dict(q=r'For $\ce{2A + B -> 2C}$ (elementary), how does the rate change if the volume of the vessel is reduced to one-third?', m=2, steps=[
  (r'Rate $=k[A]^2[B]$; concentrations become 3 times', '1'), (r'New rate $=k(3[A])^2(3[B])=27\times$ rate. Order stays 3.', '1')], ans='Rate becomes 27 times; order unchanged'),
 dict(q=r'Show that for a first order reaction, time for 99.9% completion is 10 times the half-life.', m=2, steps=[
  (r'$t_{99.9}=\dfrac{2.303}{k}\log\dfrac{100}{0.1}=\dfrac{2.303\times3}{k}=\dfrac{6.909}{k}$', '1'), (r'$t_{1/2}=\dfrac{0.693}{k}$ ⇒ ratio ≈ 10', '1')], ans='t₉₉.₉ ≈ 10 t½'),
],
practice=[
 ('Write the unit of k for a second order reaction.', 'L mol⁻¹ s⁻¹'),
 ('What is the order if rate = k[A]^{1/2}[B]^{3/2}?', '2'),
 ('Half-life of a first order reaction is 69.3 s. Find k.', '0.01 s⁻¹'),
 ('Why does the rate of reaction increase with temperature?', 'More molecules have energy ≥ Ea (effective collisions increase)'),
 ('Give one example of a zero order reaction.', 'Decomposition of NH₃ on hot Pt surface'),
 ('What is the slope of log k vs 1/T plot?', '−Ea/2.303R'),
 ('A reaction is first order in A and second order in B. How does rate change if [B] is tripled?', '9 times'),
 ('Calculate the time for 75% completion of a first order reaction with k = 0.0693 min⁻¹.', '20 min'),
]))

CH.append(dict(n=4, name='The d- and f-Block Elements', unit='Inorganic · 7 marks', formulas=[
 ('General configuration', r'd-block: $(n-1)d^{1-10}ns^{1-2}$ · f-block: $(n-2)f^{1-14}(n-1)d^{0-1}ns^2$ · Exceptions: Cr $3d^54s^1$, Cu $3d^{10}4s^1$'),
 ('Transition element', r'Partly filled d-orbitals in atom or common ion. Zn, Cd, Hg ($d^{10}$) are not transition metals. Ag and Cu are ($\ce{Ag^{2+}}$, $\ce{Cu^{2+}}$ have $d^9$).'),
 ('Properties & reasons', r'High m.p. (many unpaired e⁻ ⇒ strong metallic bonding, Cr > Mn) · variable oxidation states (ns and (n−1)d close) · coloured ions (d–d transition) · paramagnetism $\mu=\sqrt{n(n+2)}$ BM · catalysts (variable O.S. + surface) · interstitial compounds · alloys'),
 (r'$E^\circ$ anomalies', r'$E^\circ_{Cu^{2+}/Cu}=+0.34$ V (high $\Delta_aH$, low $\Delta_{hyd}H$) · $\ce{Mn^{3+}/Mn^{2+}}$ high (+1.57: $d^5$ stable) · $\ce{Cr^{3+}}$ stable ($t_{2g}^3$)'),
 (r'$\ce{K2Cr2O7}$', r'From chromite: $\ce{4FeCr2O4 + 8Na2CO3 + 7O2 -> 8Na2CrO4 + 2Fe2O3 + 8CO2}$ · $\ce{2CrO4^{2-} + 2H+ <=> Cr2O7^{2-} + H2O}$ · $\ce{Cr2O7^{2-} + 14H+ + 6e- -> 2Cr^{3+} + 7H2O}$'),
 (r'$\ce{KMnO4}$', r'$\ce{2MnO2 + 4KOH + O2 -> 2K2MnO4 + 2H2O}$ · acidic: $\ce{MnO4- + 8H+ + 5e- -> Mn^{2+} + 4H2O}$ · neutral/alkaline: $\ce{MnO4- + 2H2O + 3e- -> MnO2 + 4OH-}$'),
 (r'$\ce{KMnO4}$ reactions', r'Acidic: $\ce{10I- + 2MnO4- + 16H+ -> 2Mn^{2+} + 8H2O + 5I2}$ · alkaline: $\ce{2MnO4- + H2O + I- -> 2MnO2 + 2OH- + IO3-}$ · on standing in acid: $\ce{4MnO4- + 4H+ -> 4MnO2 + 3O2 + 2H2O}$'),
 ('Lanthanoids & actinoids', r'Lanthanoid contraction (poor shielding by 4f) ⇒ Zr ≈ Hf in size. Common O.S. +3; Ce$^{4+}$ (oxidant), Eu$^{2+}$/Yb$^{2+}$ (reductant). Actinoids: wide range of O.S. (5f, 6d, 7s energies close), radioactive.'),
], tricks=['Colour/paramagnetism question: write the ion\'s d-electron count first. d⁰ and d¹⁰ ⇒ colourless & diamagnetic (Sc³⁺, Ti⁴⁺, Zn²⁺, Cu⁺).',
 'Magnetic moment: n = 1,2,3,4,5 ⇒ 1.73, 2.83, 3.87, 4.90, 5.92 BM.',
 '"Why?" answers: always name the electronic configuration (d⁵ half-filled, d¹⁰ full, t₂g³) — examiners give the mark for it.'],
solved=[
 dict(q=r'Calculate the spin-only magnetic moment of $\ce{Fe^{2+}}$ (Z = 26).', m=2, steps=[
  (r'$\ce{Fe^{2+}}$: $[Ar]3d^6$ ⇒ 4 unpaired electrons', '1'), (r'$\mu=\sqrt{4(4+2)}=\sqrt{24}=4.90$ BM', '1')], ans='4.90 BM'),
 dict(q='Why do transition metals and their compounds act as good catalysts?', m=2, steps=[
  ('They show variable oxidation states, so they form unstable intermediates easily.', '1'),
  ('They provide a large surface area for adsorption (e.g. Fe in Haber process, V₂O₅ in Contact process).', '1')], ans='Variable O.S. + surface adsorption'),
 dict(q=r'Write ionic equations for the oxidising action of $\ce{KMnO4}$ with $\ce{I-}$ in acidic and alkaline medium.', m=2, steps=[
  (r'Acidic: $\ce{10I- + 2MnO4- + 16H+ -> 2Mn^{2+} + 8H2O + 5I2}$', '1'), (r'Alkaline: $\ce{2MnO4- + H2O + I- -> 2MnO2 + 2OH- + IO3-}$', '1')], ans='See equations'),
 dict(q='Why is Cr²⁺ reducing while Mn³⁺ is oxidising, though both are d⁴?', m=2, steps=[
  ('Cr²⁺ → Cr³⁺ gives d³ (half-filled t₂g, very stable) ⇒ Cr²⁺ loses an electron easily: reducing.', '1'),
  ('Mn³⁺ → Mn²⁺ gives d⁵ (half-filled, extra stable) ⇒ Mn³⁺ gains an electron: oxidising.', '1')], ans='Stability of d³ (Cr³⁺) and d⁵ (Mn²⁺)'),
],
practice=[
 ('Why is Zn not regarded as a transition element?', 'Zn and Zn²⁺ both have completely filled 3d¹⁰'),
 ('Name a lanthanoid that shows +4 oxidation state.', 'Ce (Ce⁴⁺)'),
 ('What is lanthanoid contraction? Give one consequence.', 'Steady decrease in size; Zr and Hf have almost same radius'),
 ('Why do transition metals form interstitial compounds?', 'Small atoms (H, C, N) trapped in their crystal lattice voids'),
 ('Why is Cu⁺ unstable in aqueous solution?', 'Disproportionates: high hydration enthalpy of Cu²⁺ compensates 2nd IE'),
 ('What happens when an acidic solution of KMnO₄ stands for some time?', 'Decomposes to MnO₂ and O₂ (slow)'),
 ('Calculate μ for Mn²⁺ (Z = 25).', '5.92 BM'),
 ('Why do actinoids show a wider range of oxidation states than lanthanoids?', '5f, 6d and 7s energies are comparable'),
]))

CH.append(dict(n=5, name='Coordination Compounds', unit='Inorganic · 7 marks', formulas=[
 ('Terms', r'Coordination number = number of donor atoms bonded · Denticity: mono (Cl⁻, NH₃), bi (en, $\ce{C2O4^{2-}}$), hexa (EDTA⁴⁻) · Ambidentate: $\ce{NO2-}$/ONO⁻, SCN⁻/NCS⁻'),
 ("Werner's theory", r'Primary valency = oxidation state (ionisable) · Secondary valency = coordination number (non-ionisable, directional)'),
 ('IUPAC naming', r'Cation first · ligands alphabetical (di/tri ignored) · anionic ligands end in -o (chlorido, cyanido, oxalato) · metal in anion ends -ate (ferrate, argentate, cuprate) · O.S. in Roman numerals'),
 ('Isomerism', r'Structural: ionisation ([Co(NH₃)₅SO₄]Cl vs [Co(NH₃)₅Cl]SO₄), linkage, coordination, solvate · Stereo: geometrical (MA₄B₂ cis/trans, MA₃B₃ fac/mer), optical ([Co(en)₃]³⁺)'),
 ('VBT', r'$\ce{[Ni(CN)4]^{2-}}$ dsp² square planar, diamagnetic · $\ce{[NiCl4]^{2-}}$ sp³ tetrahedral, paramagnetic · $\ce{[Ni(CO)4]}$ sp³, diamagnetic · $\ce{[Co(NH3)6]^{3+}}$ d²sp³ inner orbital, diamagnetic · $\ce{[CoF6]^{3-}}$ sp³d² outer orbital, paramagnetic'),
 ('CFT (octahedral)', r'$e_g$ ($d_{x^2-y^2}$, $d_{z^2}$) raised, $t_{2g}$ lowered by $0.4\Delta_o$ · strong field ($\Delta_o>P$): pairing · weak field: no pairing · tetrahedral $\Delta_t=\tfrac49\Delta_o$ ⇒ always high spin'),
 ('Spectrochemical series', r'$\ce{I- < Br- < SCN- < Cl- < S^{2-} < F- < OH- < C2O4^{2-} < H2O < NCS- < edta^{4-} < NH3 < en < CN- < CO}$'),
 ('Stability & uses', r'Chelate effect: polydentate ligands give more stable complexes · EDTA for Ca²⁺/Mg²⁺ (hardness), cisplatin (cancer), Wilkinson catalyst, $\ce{[Ag(CN)2]-}$ in extraction of Ag/Au'),
], tricks=['CFT config: Co³⁺ = d⁶. With F⁻ (weak) t₂g⁴e_g² (4 unpaired); with NH₃/CN⁻ (strong) t₂g⁶e_g⁰ (diamagnetic).',
 'Naming trap: [Ag(NH₃)₂][Ag(CN)₂] = diamminesilver(I) dicyanidoargentate(I). Anion metal → Latin name + ate.',
 'Ionisation isomers test: add BaCl₂ (white ppt of BaSO₄ if SO₄²⁻ is outside) or AgNO₃ (white AgCl if Cl⁻ outside).'],
solved=[
 dict(q=r'Write the IUPAC names: (i) $\ce{K3[Fe(C2O4)3]}$ (ii) $\ce{[Co(NH3)5Cl]Cl2}$', m=2, steps=[
  ('(i) Potassium trioxalatoferrate(III)', '1'), ('(ii) Pentaamminechloridocobalt(III) chloride', '1')], ans='See steps'),
 dict(q=r'Using VBT, explain hybridisation, shape and magnetic behaviour of $\ce{[Fe(CN)6]^{3-}}$ (Fe = 26).', m=3, steps=[
  (r'$\ce{Fe^{3+}}$: $3d^5$; CN⁻ is strong field ⇒ pairing gives 1 unpaired electron', '1'),
  (r'Two empty 3d + 4s + three 4p ⇒ $d^2sp^3$ (inner orbital)', '1'), ('Octahedral, paramagnetic (1 unpaired e⁻)', '1')], ans='d²sp³, octahedral, paramagnetic'),
 dict(q=r'Write the CFT configuration of $\ce{[CoF6]^{3-}}$ and $\ce{[Co(NH3)6]^{3+}}$.', m=2, steps=[
  (r'$\ce{[CoF6]^{3-}}$ (weak field, d⁶): $t_{2g}^4e_g^2$ — 4 unpaired', '1'), (r'$\ce{[Co(NH3)6]^{3+}}$ (strong field): $t_{2g}^6e_g^0$ — diamagnetic', '1')], ans='t₂g⁴e_g² ; t₂g⁶e_g⁰'),
 dict(q=r'Why is $\ce{[NiCl4]^{2-}}$ paramagnetic but $\ce{[Ni(CO)4]}$ diamagnetic, though both are tetrahedral?', m=2, steps=[
  (r'$\ce{[NiCl4]^{2-}}$: Ni²⁺ $3d^8$, Cl⁻ weak ⇒ 2 unpaired e⁻ ⇒ paramagnetic', '1'), (r'$\ce{[Ni(CO)4]}$: Ni(0) $3d^84s^2$, CO strong ⇒ $3d^{10}$, all paired ⇒ diamagnetic', '1')], ans='Oxidation state & ligand field strength differ'),
],
practice=[
 ('What is the coordination number of Co in [Co(en)₃]³⁺?', '6'),
 ('Write the formula of tetraamminediaquacobalt(III) chloride.', '[Co(NH₃)₄(H₂O)₂]Cl₃'),
 ('Which isomerism is shown by [Co(NH₃)₅(NO₂)]Cl₂ and [Co(NH₃)₅(ONO)]Cl₂?', 'Linkage isomerism'),
 ('Draw / name the isomers of [Pt(NH₃)₂Cl₂].', 'cis and trans (geometrical)'),
 ('Why are low spin tetrahedral complexes rarely formed?', 'Δt is small (4/9 Δo), less than pairing energy'),
 ('What is the secondary valency of Co in [Co(NH₃)₅(NO₂)]²⁺?', '6'),
 ('Give the hybridisation of [Ni(CN)₄]²⁻.', 'dsp², square planar, diamagnetic'),
 ('Why is [Co(en)₃]³⁺ optically active?', 'No plane of symmetry; non-superimposable mirror images'),
]))

CH.append(dict(n=6, name='Haloalkanes and Haloarenes', unit='Organic · 6 marks', formulas=[
 ('Preparation', r'$\ce{ROH + HX ->[ZnCl2] RX}$ · $\ce{ROH + SOCl2 -> RCl + SO2 ^ + HCl ^}$ (best) · Finkelstein $\ce{RCl + NaI ->[acetone] RI + NaCl}$ · Swarts $\ce{CH3Br + AgF -> CH3F}$ · Sandmeyer $\ce{ArN2+ ->[CuCl/HCl] ArCl}$'),
 ('$S_N2$', r'One step, rate $=k[RX][Nu^-]$, inversion of configuration (Walden), $\ce{CH3X} > 1^\circ > 2^\circ > 3^\circ$'),
 ('$S_N1$', r'Two steps via carbocation, rate $=k[RX]$, racemisation, $3^\circ > 2^\circ > 1^\circ > \ce{CH3X}$; polar protic solvent'),
 ('Elimination', r'Alc. KOH ⇒ alkene (Saytzeff: more substituted alkene major) · aq. KOH ⇒ alcohol (substitution)'),
 ('Name reactions', r'Wurtz $\ce{2RX + 2Na ->[dry ether] R-R}$ · Wurtz–Fittig $\ce{ArX + RX + 2Na -> Ar-R}$ · Fittig $\ce{2ArX + 2Na -> Ar-Ar}$ · Grignard $\ce{RX + Mg ->[dry ether] RMgX}$'),
 ('Haloarenes: low reactivity', r'C–X has partial double bond (resonance) · $sp^2$ carbon (shorter, stronger bond) · phenyl cation unstable · e⁻-rich ring repels Nu⁻. –NO₂ at o/p increases reactivity.'),
 ('Haloarene ESR', r'X is deactivating but o/p directing: chlorination, nitration, sulphonation, Friedel–Crafts give o- and p- products'),
 ('Uses / effects', r'$\ce{CHCl3}$ stored in dark brown bottles ($\ce{2CHCl3 + O2 -> 2COCl2 + 2HCl}$, phosgene) · DDT non-biodegradable · freons deplete ozone'),
], tricks=['Optical activity question: chiral C = 4 different groups. 2-bromobutane is chiral; 1-bromobutane is not.',
 'SN1 vs SN2 in a case: rate depends on [RX] only ⇒ SN1 ⇒ 3° halide ⇒ racemisation. Depends on both ⇒ SN2 ⇒ inversion.',
 'Boiling point: RI > RBr > RCl > RF; among isomers, more branching ⇒ lower b.p. p-Dichlorobenzene has higher m.p. (symmetry).'],
solved=[
 dict(q='C₄H₉Br (X) hydrolyses with rate depending only on [X]. Its optically active isomer Y reacts with rate depending on [Y] and [OH⁻]. Identify X and Y and the stereochemistry.', m=3, steps=[
  ('X: rate = k[X] ⇒ SN1 ⇒ 3° halide: (CH₃)₃C–Br (2-bromo-2-methylpropane)', '1'),
  ('Y: optically active, SN2 ⇒ CH₃CH(Br)CH₂CH₃ (2-bromobutane)', '1'),
  ('SN1 (X) goes through a planar carbocation ⇒ attack from both faces ⇒ racemisation; SN2 (Y) is backside attack ⇒ inversion of configuration.', '1')], ans='X = tert-butyl bromide (SN1); Y = 2-bromobutane (SN2, inversion)'),
 dict(q='Why are haloarenes less reactive towards nucleophilic substitution? Give two reasons.', m=2, steps=[
  ('Resonance gives C–X partial double-bond character, hard to break.', '1'), ('sp² carbon holds the C–X bond more tightly (shorter bond); also the phenyl cation is unstable.', '1')], ans='Resonance + sp² hybridisation'),
 dict(q=r'Complete: (i) $\ce{CH3CH2Br + KCN ->}$ (ii) $\ce{CH3CH2Br + AgCN ->}$', m=2, steps=[
  (r'(i) $\ce{CH3CH2CN}$ (KCN ionic, attacks through C)', '1'), (r'(ii) $\ce{CH3CH2NC}$ (AgCN covalent, attacks through N)', '1')], ans='Nitrile vs isocyanide'),
 dict(q='Arrange in increasing order of SN2 reactivity: 2-bromo-2-methylbutane, 1-bromopentane, 2-bromopentane.', m=1, steps=[('Steric hindrance increases from 1° to 3°', '1')], ans='3° < 2° < 1° (2-bromo-2-methylbutane < 2-bromopentane < 1-bromopentane)'),
],
practice=[
 ('Why is chloroform stored in dark coloured bottles?', 'Light + air oxidise it to poisonous phosgene'),
 ('Name the reaction: CH₃Br + AgF → CH₃F + AgBr', 'Swarts reaction'),
 ('Which is more reactive in SN1: C₆H₅CH₂Cl or C₆H₅CHClC₆H₅?', 'C₆H₅CHClC₆H₅ (more stable carbocation)'),
 ('What is racemisation?', 'Conversion of an optically active compound into a 1:1 racemic mixture'),
 ('Why is thionyl chloride preferred for preparing alkyl chlorides?', 'By-products SO₂, HCl are gases — pure RCl'),
 ('Write the major product of 2-bromobutane + alc. KOH.', 'But-2-ene (Saytzeff)'),
 ('Write the product of chlorobenzene + CH₃Cl + Na (dry ether).', 'Toluene (Wurtz–Fittig)'),
 ('Why do haloalkanes undergo nucleophilic substitution easily?', 'Polar C–X bond; carbon is electron deficient'),
]))

CH.append(dict(n=7, name='Alcohols, Phenols and Ethers', unit='Organic · 6 marks', formulas=[
 ('Preparation of alcohols', r'Hydration of alkenes (Markovnikov) · hydroboration–oxidation (anti-Markovnikov) · reduction of CHO/CO/COOH ($\ce{LiAlH4}$, $\ce{NaBH4}$) · Grignard + HCHO ⇒ 1°, + RCHO ⇒ 2°, + ketone ⇒ 3°'),
 ('Phenol preparation', r'Cumene process (phenol + acetone) · from $\ce{C6H5N2+Cl-}$ + warm water · from chlorobenzene (Dow, NaOH 623 K, 300 atm) · from benzenesulphonic acid'),
 ('Acidity', r'Phenol > water > alcohol (phenoxide resonance-stabilised) · EWG (–NO₂) increases, EDG (–CH₃) decreases acidity · picric acid strongest'),
 ('Alcohol tests & oxidation', r'Lucas test (conc. HCl + $\ce{ZnCl2}$): 3° immediate turbidity, 2° ~5 min, 1° none at RT · 1° ⇒ aldehyde (PCC) ⇒ acid · 2° ⇒ ketone · 3° resistant · Cu/573 K: 1° aldehyde, 2° ketone, 3° alkene'),
 ('Phenol reactions', r'Br₂ water ⇒ 2,4,6-tribromophenol (white ppt) · dil. HNO₃ (low T) ⇒ o- + p-nitrophenol · conc. HNO₃ ⇒ picric acid · Kolbe: $\ce{C6H5ONa + CO2}$ ⇒ salicylic acid · Reimer–Tiemann: $\ce{CHCl3}$ + NaOH ⇒ salicylaldehyde'),
 ('Ethers', r'Williamson: $\ce{RONa + R^{\prime}X -> ROR^{\prime}}$ (use 1° halide; 3° gives alkene) · cleavage by HI: $\ce{ROR^{\prime} + HI -> ROH + R^{\prime}I}$ (smaller group → iodide; for 3° alkyl, SN1 gives 3° iodide) · anisole + HI ⇒ phenol + $\ce{CH3I}$'),
 ('Anisole ESR', r'–OCH₃ activating, o/p directing: Friedel–Crafts acylation gives 4-methoxyacetophenone (major) + 2-methoxy'),
 ('Distinguish tests', r'Phenol: neutral $\ce{FeCl3}$ violet colour · ethanol: iodoform test (yellow $\ce{CHI3}$) · 2-propanol: iodoform +ve'),
], tricks=['Aspirin = acetylation of salicylic acid (2-hydroxybenzoic acid) with acetic anhydride.',
 'o-Nitrophenol is steam volatile (intramolecular H-bond); p-nitrophenol is not (intermolecular H-bond).',
 'Alcohols have higher b.p. than ethers/hydrocarbons of similar mass: intermolecular H-bonding.'],
solved=[
 dict(q='Write the reactions: (a) Reimer–Tiemann (b) Kolbe\'s reaction (c) Friedel–Crafts acylation of anisole.', m=3, steps=[
  (r'(a) Phenol $\ce{->[CHCl3, aq. NaOH][H+]}$ salicylaldehyde (2-hydroxybenzaldehyde)', '1'),
  (r'(b) Sodium phenoxide $\ce{->[CO2, 400 K, 4-7 atm][H+]}$ salicylic acid', '1'),
  (r'(c) Anisole + $\ce{CH3COCl ->[anhyd. AlCl3]}$ 4-methoxyacetophenone (major) + 2-methoxyacetophenone', '1')], ans='See steps'),
 dict(q='Why is phenol more acidic than ethanol?', m=2, steps=[
  ('Phenoxide ion is stabilised by resonance (negative charge delocalised over the ring).', '1'), ('Ethoxide has no resonance; ethyl group (+I) intensifies the charge.', '1')], ans='Resonance stabilisation of phenoxide'),
 dict(q=r'Give the major products when $\ce{(CH3)3C-O-CH3}$ is heated with HI.', m=2, steps=[
  ('3° alkyl group gives a stable carbocation ⇒ SN1 cleavage.', '1'), (r'Products: $\ce{(CH3)3C-I + CH3OH}$', '1')], ans='tert-butyl iodide + methanol'),
 dict(q='How will you distinguish between phenol and ethanol?', m=1, steps=[('Neutral FeCl₃: phenol gives violet colour; ethanol does not. (Or Br₂ water: phenol white ppt.)', '1')], ans='FeCl₃ test'),
],
practice=[
 ('Why is the C–O–H bond angle in alcohols slightly less than tetrahedral?', 'Lone pair–lone pair repulsion on O'),
 ('Write the product of phenol + Br₂ in CS₂ at low temperature.', 'Mixture of o- and p-bromophenol'),
 ('Why can\'t di-tert-butyl ether be made by Williamson synthesis?', '3° halide undergoes elimination with alkoxide'),
 ('Name the reagent for oxidising a 1° alcohol to an aldehyde.', 'PCC (pyridinium chlorochromate)'),
 ('Arrange in increasing acidity: phenol, p-nitrophenol, p-cresol.', 'p-cresol < phenol < p-nitrophenol'),
 ('Write the cumene process products.', 'Phenol + acetone'),
 ('Which gives the Lucas test fastest: butan-1-ol, butan-2-ol, 2-methylpropan-2-ol?', '2-methylpropan-2-ol (3°)'),
 ('Product of ethanol with conc. H₂SO₄ at 443 K?', 'Ethene (dehydration)'),
]))

CH.append(dict(n=8, name='Aldehydes, Ketones and Carboxylic Acids', unit='Organic · 8 marks', formulas=[
 ('Preparation', r'Rosenmund: $\ce{RCOCl ->[H2, Pd-BaSO4] RCHO}$ · Stephen: $\ce{RCN ->[SnCl2/HCl][H3O+] RCHO}$ · DIBAL-H: nitrile/ester → aldehyde · Etard: toluene $\ce{->[CrO2Cl2]}$ benzaldehyde · Gatterman–Koch: benzene + CO + HCl ⇒ benzaldehyde'),
 ('Nucleophilic addition', r'Reactivity: HCHO > RCHO > RCOR (steric + electronic) · HCN ⇒ cyanohydrin · $\ce{NaHSO3}$ adduct · $\ce{NH2-Z}$ ⇒ oxime ($\ce{NH2OH}$), hydrazone, 2,4-DNP (orange ppt), semicarbazone — weakly acidic medium (pH ~3.5)'),
 ('Reduction', r'Clemmensen: Zn–Hg/conc. HCl ⇒ $\ce{CH2}$ · Wolff–Kishner: $\ce{NH2NH2}$, KOH/glycol ⇒ $\ce{CH2}$ · $\ce{NaBH4}$/$\ce{LiAlH4}$ ⇒ alcohol'),
 ('α-H reactions', r'Aldol (dil. NaOH): aldehydes/ketones with α-H ⇒ β-hydroxy carbonyl ⇒ α,β-unsaturated on heating · Cannizzaro (conc. NaOH): no α-H (HCHO, PhCHO) ⇒ alcohol + acid salt · α-H acidic (resonance-stabilised enolate)'),
 ('Tests', r"Tollens' (silver mirror) & Fehling's (red $\ce{Cu2O}$): aldehydes (aromatic aldehydes don't give Fehling's) · Iodoform: $\ce{CH3CO-}$ or $\ce{CH3CH(OH)-}$ ⇒ yellow $\ce{CHI3}$ · NaHCO₃: acids give $\ce{CO2}$ brisk effervescence"),
 ('Carboxylic acids', r'From 1° alcohol/aldehyde oxidation, nitrile hydrolysis, Grignard + $\ce{CO2}$, alkylbenzene + $\ce{KMnO4}$ ⇒ benzoic acid · HVZ: $\ce{RCH2COOH ->[X2/red P]}$ α-halo acid · decarboxylation: soda lime ⇒ alkane'),
 ('Acidity order', r'EWG increases acidity: $\ce{CF3COOH > CCl3COOH > Cl2CHCOOH > ClCH2COOH > HCOOH > C6H5COOH > CH3COOH}$ · higher b.p. than alcohols (dimers via H-bonding)'),
 ('Name reactions', r'Kolbe electrolysis: $\ce{2RCOONa}$ ⇒ R–R · Cross aldol · Haloform · Benzoin is NOT in syllabus; know Rosenmund, Stephen, Etard, Gatterman–Koch, Clemmensen, Wolff–Kishner, Aldol, Cannizzaro, HVZ'),
], tricks=['C₅H₁₀O type puzzles: positive iodoform + negative Tollens ⇒ methyl ketone (pentan-2-one). Cannizzaro ⇒ no α-H: 2,2-dimethylpropanal.',
 'Ketone → benzoic acid: acetophenone with NaOCl (haloform) or KMnO₄; ethylbenzene with KMnO₄/KOH then H⁺.',
 'Strongly acidic medium kills the nucleophile (NH₃ gets protonated to NH₄⁺) ⇒ addition needs weakly acidic pH.'],
solved=[
 dict(q='An organic compound C₅H₁₀O does not give Tollens\' test but gives a positive iodoform test. Identify it and write the iodoform reaction.', m=2, steps=[
  ('No Tollens ⇒ ketone; iodoform +ve ⇒ CH₃CO– group ⇒ pentan-2-one, CH₃COCH₂CH₂CH₃ (or 3-methylbutan-2-one).', '1'),
  (r'$\ce{CH3COC3H7 + 3NaOI -> CHI3 v + C3H7COONa + 2NaOH}$', '1')], ans='Pentan-2-one'),
 dict(q='Give reasons: (a) Carboxylic acids boil higher than alcohols of similar mass. (b) α-hydrogens of carbonyl compounds are acidic.', m=2, steps=[
  ('(a) Acids form stable dimers by two H-bonds; stronger association than in alcohols.', '1'), ('(b) The carbanion (enolate) formed is resonance stabilised by C=O.', '1')], ans='See steps'),
 dict(q='Arrange in increasing order of reactivity towards HCN: di-tert-butyl ketone, acetaldehyde, acetone.', m=1, steps=[('More alkyl groups / bulk ⇒ less electrophilic and more hindered C=O', '1')], ans='Di-tert-butyl ketone < Acetone < Acetaldehyde'),
 dict(q='Convert: (i) Ethanenitrile to ethanal (ii) Ethylbenzene to benzoic acid.', m=2, steps=[
  (r'(i) Stephen: $\ce{CH3CN ->[SnCl2/HCl] CH3CH=NH ->[H3O+] CH3CHO}$ (or DIBAL-H)', '1'), (r'(ii) $\ce{C6H5CH2CH3 ->[KMnO4/KOH, \Delta] C6H5COOK ->[H3O+] C6H5COOH}$', '1')], ans='See steps'),
],
practice=[
 ('Why does benzaldehyde not give Fehling\'s test?', 'Aromatic aldehydes don\'t reduce Fehling\'s solution'),
 ('Name the reaction: 2HCHO + conc. NaOH → CH₃OH + HCOONa', 'Cannizzaro reaction'),
 ('How will you distinguish benzoic acid and ethyl benzoate?', 'NaHCO₃: benzoic acid gives CO₂ effervescence'),
 ('Which is more acidic: ClCH₂COOH or CH₃COOH? Why?', 'ClCH₂COOH: −I effect of Cl stabilises the anion'),
 ('Write the product of acetone + 2,4-DNP.', 'Acetone 2,4-dinitrophenylhydrazone (orange-red ppt)'),
 ('Name the reagent for Clemmensen reduction.', 'Zn–Hg / conc. HCl'),
 ('Write the HVZ reaction of CH₃COOH.', 'Cl₂/red P ⇒ ClCH₂COOH'),
 ('Which compound does not undergo aldol: CH₃CHO, HCHO, CH₃COCH₃?', 'HCHO (no α-H)'),
]))

CH.append(dict(n=9, name='Amines', unit='Organic · 6 marks', formulas=[
 ('Preparation', r'Reduction of nitro compounds (Fe/HCl) · ammonolysis of RX (mixture) · nitrile reduction ($\ce{LiAlH4}$) · Gabriel phthalimide ⇒ pure 1° aliphatic amine (not aromatic) · Hoffmann bromamide: $\ce{RCONH2 + Br2 + 4NaOH -> RNH2}$ (one C less)'),
 ('Basicity (gas vs water)', r'In water: $\ce{(CH3)2NH > CH3NH2 > (CH3)3N > NH3}$ (inductive + H-bonding/solvation + steric) · aromatic amines weaker than $\ce{NH3}$ (lone pair delocalised into ring) · lower $pK_b$ = stronger base'),
 ('Hinsberg test', r'Benzenesulphonyl chloride: 1° ⇒ sulphonamide soluble in KOH · 2° ⇒ insoluble in KOH · 3° ⇒ no reaction'),
 ('Carbylamine test', r'1° amines only: $\ce{RNH2 + CHCl3 + 3KOH -> RNC + 3KCl + 3H2O}$ (foul-smelling isocyanide)'),
 ('Diazotisation', r'$\ce{C6H5NH2 + NaNO2 + 2HCl ->[273-278 K] C6H5N2+Cl- + NaCl + 2H2O}$ · Sandmeyer (CuCl, CuBr, CuCN), Gatterman (Cu/HX), $\ce{H3PO2}$ ⇒ benzene, warm water ⇒ phenol, KI ⇒ iodobenzene, $\ce{HBF4}$ ⇒ fluorobenzene'),
 ('Coupling', r'$\ce{C6H5N2+Cl-}$ + phenol (alkaline) ⇒ p-hydroxyazobenzene (orange dye) · + aniline (acidic) ⇒ p-aminoazobenzene (yellow)'),
 ('Aniline ESR', r'Br₂ water ⇒ 2,4,6-tribromoaniline (white ppt) · direct nitration ⇒ 51% p, 47% m (anilinium ion is m-directing), 2% o · acetylation first to control reactivity · no Friedel–Crafts (forms salt with $\ce{AlCl3}$)'),
 ('Acylation', r'$\ce{C6H5NH2 + CH3COCl ->[pyridine] C6H5NHCOCH3}$ (acetanilide) · benzoylation with $\ce{C6H5COCl}$/base'),
], tricks=['C₃H₉N + Hinsberg product insoluble in alkali ⇒ 2° amine: N-methylethanamine (CH₃NHC₂H₅).',
 'CH₃NH₂ is a stronger base than (CH₃)₃N in water: 3° amine cation is poorly solvated by H-bonding and N is crowded.',
 'Aniline → benzonitrile: diazotise (NaNO₂/HCl, 0–5 °C), then CuCN/KCN (Sandmeyer).'],
solved=[
 dict(q='Arrange in increasing order of basic strength in water: C₆H₅NH₂, (C₂H₅)₂NH, NH₃, C₂H₅NH₂.', m=1, steps=[('Aromatic weakest; 2° aliphatic strongest for ethyl series', '1')], ans='C₆H₅NH₂ < NH₃ < C₂H₅NH₂ < (C₂H₅)₂NH'),
 dict(q='Why is the –NH₂ group of aniline acetylated before nitration?', m=2, steps=[
  ('Direct nitration oxidises aniline and forms anilinium ion (meta product ~47%).', '1'), ('Acetylation reduces the activating effect and protects –NH₂ ⇒ p-nitro product mainly; hydrolysis gives p-nitroaniline.', '1')], ans='To control reactivity & protect –NH₂'),
 dict(q='Convert aniline to (i) benzonitrile (ii) phenol.', m=2, steps=[
  (r'(i) $\ce{C6H5NH2 ->[NaNO2/HCl, 273 K] C6H5N2+Cl- ->[CuCN/KCN] C6H5CN}$', '1'), (r'(ii) $\ce{C6H5N2+Cl- ->[H2O, warm] C6H5OH + N2 + HCl}$', '1')], ans='See steps'),
 dict(q='Give a chemical test to distinguish ethylamine and diethylamine.', m=1, steps=[('Carbylamine test: ethylamine (1°) gives foul smell of isocyanide; diethylamine does not.', '1')], ans='Carbylamine test'),
],
practice=[
 ('Why do primary amines have higher b.p. than tertiary amines?', 'Intermolecular H-bonding (no N–H in 3°)'),
 ('Why is Gabriel phthalimide not used for aromatic amines?', 'Aryl halides don\'t undergo SN with phthalimide anion'),
 ('Write the Hoffmann bromamide product of benzamide.', 'Aniline'),
 ('Why does aniline not undergo Friedel–Crafts reaction?', 'Forms salt with AlCl₃ (Lewis acid); ring deactivated'),
 ('Arrange in increasing pKb: C₆H₅NH₂, C₆H₅NHCH₃, C₂H₅NH₂.', 'C₂H₅NH₂ < C₆H₅NHCH₃ < C₆H₅NH₂'),
 ('What is the product of benzenediazonium chloride + H₃PO₂?', 'Benzene'),
 ('Name the dye formed by coupling with phenol.', 'p-Hydroxyazobenzene (orange)'),
 ('Which amine gives N,N-diethylbenzenesulphonamide with Hinsberg reagent?', 'Diethylamine (2°)'),
]))

CH.append(dict(n=10, name='Biomolecules', unit='Organic · 7 marks', formulas=[
 ('Carbohydrates', r'Monosaccharides (glucose, fructose) · disaccharides: sucrose (glucose + fructose, non-reducing, C1–C2), maltose (α-glucose C1–C4, reducing), lactose (galactose + glucose, β C1–C4, reducing) · polysaccharides: starch (amylose + amylopectin), cellulose (β-glucose), glycogen'),
 ('Glucose reactions', r'HI/heat ⇒ n-hexane (straight chain) · $\ce{NH2OH}$ ⇒ oxime, HCN ⇒ cyanohydrin (C=O) · $\ce{Br2}$ water ⇒ gluconic acid (CHO) · conc. $\ce{HNO3}$ ⇒ saccharic acid · acetic anhydride ⇒ pentaacetate (5 –OH)'),
 ('Open-chain failures', r"No Schiff's test, no $\ce{NaHSO3}$ adduct, pentaacetate doesn't react with $\ce{NH2OH}$ ⇒ no free –CHO ⇒ cyclic hemiacetal (pyranose); α and β anomers at C1; mutarotation"),
 ('Proteins', r'α-amino acids; essential (from diet: valine, leucine, lysine...) vs non-essential (body makes: glycine, alanine) · zwitterion · peptide bond –CO–NH– · structures: 1° (sequence), 2° (α-helix, β-pleated by H-bonds), 3° (folding), 4° (subunits) · denaturation destroys 2°/3°, 1° intact'),
 ('Enzymes', r'Biocatalysts, highly specific; work at optimum pH & temperature; lower activation energy'),
 ('Vitamins (deficiency)', r'A: night blindness, xerophthalmia · B₁: beri-beri · B₂: cheilosis · B₆: convulsions · B₁₂: pernicious anaemia · C: scurvy · D: rickets · E: fragile RBCs, muscular weakness · K: delayed blood clotting · Fat-soluble A, D, E, K; water-soluble B, C'),
 ('Nucleic acids', r'Nucleotide = base + sugar + phosphate · DNA: deoxyribose, A, G, C, T, double helix (A=T, G≡C) · RNA: ribose, A, G, C, U, single strand · nucleoside = base + sugar'),
 ('Linkages', r'Glycosidic (sugars, via O) · Peptide (amino acids, –CO–NH–) · Phosphodiester (nucleotides, 3′–5′)'),
], tricks=['Glucose with HI ⇒ n-hexane proves the 6 C straight chain. Gluconic acid (Br₂ water) proves –CHO.',
 'Sucrose is non-reducing because both anomeric carbons (C1 of glucose, C2 of fructose) are in the glycosidic bond.',
 'Invert sugar: hydrolysis of sucrose changes rotation from + (dextro) to − (laevo) because fructose is strongly laevo.'],
solved=[
 dict(q='Write the reactions of D-glucose with (a) HI (b) Br₂ water (c) conc. HNO₃.', m=3, steps=[
  (r'(a) $\ce{C6H12O6 ->[HI, \Delta] CH3(CH2)4CH3}$ (n-hexane)', '1'), (r'(b) $\ce{->[Br2 water]}$ gluconic acid $\ce{HOCH2(CHOH)4COOH}$', '1'), (r'(c) $\ce{->[HNO3]}$ saccharic (glucaric) acid $\ce{HOOC(CHOH)4COOH}$', '1')], ans='n-Hexane, gluconic acid, saccharic acid'),
 dict(q='Differentiate: (i) peptide and glycosidic linkage (ii) essential and non-essential amino acids.', m=2, steps=[
  ('(i) Peptide: –CO–NH– between amino acids in proteins; glycosidic: C–O–C between monosaccharides.', '1'), ('(ii) Essential must come from diet; non-essential are synthesised in the body.', '1')], ans='See steps'),
 dict(q='What is denaturation of protein? Give an example.', m=2, steps=[('Loss of biological activity when 2° and 3° structure is destroyed by heat/pH change; 1° structure stays.', '1'), ('Boiling egg (albumin coagulates), curdling of milk.', '1')], ans='See steps'),
 dict(q='Which vitamin deficiency causes increased fragility of RBCs and muscular weakness?', m=1, steps=[('Vitamin E (tocopherol)', '1')], ans='Vitamin E'),
],
practice=[
 ('Name the sugar present in milk.', 'Lactose'),
 ('Why can\'t vitamin C be stored in the body?', 'Water soluble — excreted in urine'),
 ('What are anomers?', 'Cyclic isomers differing only at C1 (α and β glucose)'),
 ('Which base is present in RNA but not in DNA?', 'Uracil'),
 ('What is a zwitterion?', 'Dipolar ion H₃N⁺–CHR–COO⁻'),
 ('Name the linkage joining nucleotides.', 'Phosphodiester'),
 ('Why is sucrose called invert sugar on hydrolysis?', 'Sign of rotation changes from dextro to laevo'),
 ('What type of bonding stabilises α-helix?', 'Intramolecular H-bonding between C=O and N–H'),
]))

UNITS = [('1', 'Solutions', '1', 7), ('2', 'Electrochemistry', '2', 9), ('3', 'Chemical Kinetics', '3', 7), ('4', 'd- and f-Block Elements', '4', 7), ('5', 'Coordination Compounds', '5', 7),
         ('6', 'Haloalkanes and Haloarenes', '6', 6), ('7', 'Alcohols, Phenols and Ethers', '7', 6), ('8', 'Aldehydes, Ketones and Carboxylic Acids', '8', 8), ('9', 'Amines', '9', 6), ('10', 'Biomolecules', '10', 7)]
