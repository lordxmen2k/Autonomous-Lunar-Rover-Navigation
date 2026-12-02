import pathlib
import re

BS = chr(92)

# ---- the bibliography, as a real thebibliography so \cite{} resolves ----
ENTRIES = [
 ('stentz2004', 'A. Stentz and D. Ferguson', 'Improved Path Planning Onboard the Mars Exploration Rovers',
  'NASA Jet Propulsion Laboratory, 2004', '', 'ntrs.nasa.gov'),
 ('stentz2006', 'A. Stentz and D. Ferguson', 'A D* Lite Algorithm for Planning-Based Autonomy',
  'Journal of Field Robotics, 2006', '10.1002/rob.20109', ''),
 ('carsten2007', 'J. Carsten, A. Rankin, D. Ferguson and A. Stentz', 'Path Planning on Board the Mars Exploration Rovers',
  'IEEE Aerospace Conference, 2007', '10.1109/AERO.2007.352683', ''),
 ('biesiadecki2007', 'J. Biesiadecki and others', 'Robust, Flexible Motion Control for the Mars Explorer Rovers',
  'NASA Jet Propulsion Laboratory, 2007', '', 'ntrs.nasa.gov'),
 ('nasa2024viper', 'NASA', 'NASA Ends VIPER Project, Continues Moon Exploration',
  'Release 24-094, 17 July 2024', '', 'nasa.gov'),
 ('nasa2025viper', 'NASA', 'NASA Selects Blue Origin to Deliver VIPER Rover',
  '19 September 2025', '', 'nasa.gov'),
 ('nasaOpportunity', 'NASA Science', 'Opportunity', '', '', 'science.nasa.gov'),
 ('nasaPerseverance', 'NASA Science', 'Perseverance Rover Components', '', '', 'science.nasa.gov'),
 ('zhang2024yutu', 'Authors of the Yutu-2 digital-twin study', 'Lunar rock investigation and tri-aspect characterization of lunar farside regolith by a digital twin',
  'Nature Communications, 2024', '', 'nature.com'),
 ('zhang2020change', 'Zhang and others', 'The radioisotope thermal power system on the Chang\'E 4 mission',
  'Science Advances 6(39):eaaz1334, 2020', '10.1126/sciadv.aaz1334', ''),
 ('bekker1969', 'M. G. Bekker', 'Introduction to Terrain-Vehicle Systems',
  'University of Michigan Press, Ann Arbor, 1969', '', ''),
 ('wong2010', 'J. Y. Wong', 'Terramechanics and Off-Road Vehicle Engineering, 2nd edition',
  'Butterworth-Heinemann, 2010', '', ''),
 ('gromov1996', 'V. V. Gromov, G. Heiken, S. W. Johnson, G. L. Kulcinski, J. K. Mitchell, H. H. Schmitt and R. F. Scott', 'Trafficability of Lunar Micro Rovers (Part 3)',
  'Lunar Geotechnical Institute Technical Report TR96-01, 1996', '', ''),
 ('glenn2016', 'NASA Glenn Research Center', 'Drawbar Pull (DP) Procedures for Testing Exploration Vehicles',
  '2016', '', 'ntrs.nasa.gov'),
 ('carrier1991', 'W. D. Carrier and others', 'The Lunar Regolith',
  'Cambridge University Press, 1991', '', ''),
 ('apolloLRV', 'M. C. Carr', 'Analysis of the Lunar Rover Vehicle mobility system',
  'Journal of the Lunar and Planetary Institute / MSFC-LRV study', '', 'apollojournals.org'),
 ('mittlefehldt2025', 'A. Mittlefehldt and others', 'Curiosity: Mobility and Visual Odometry Statistics',
  '2025', '', ''),
 ('loew2019', 'M. Loew and others', 'Boulder Detection Using Artificial Intelligence',
  'IEEE Transactions on Geoscience and Remote Sensing, 2019', '10.1109/TGRS.2018.2885280', ''),
 ('aussel2025', 'A. Aussel and others', 'A Quasi-Global Inventory of Lunar Boulders from Machine Learning',
  'Journal of Geophysical Research: Planets, 2025', '10.1029/2025JE008981', ''),
 ('castro2024', 'Castro and others', 'Rock, Pebble and Crater Detection for Lunar Rover Navigation',
  'International Symposium on Planetary Robotics, 2024', '10.1109/iSpaRo60631.2024.10687946', ''),
 ('fraccaro2026', 'M. Fraccaro and others', 'A Foundation Model for Lunar Science',
  'arXiv:2609.13283', 'arXiv:2609.13283', ''),
 ('omnilrs2023', 'Authors of OmniLRS', 'OmniLRS: A Synthetic Lunar Realism Simulator',
  'arXiv:2309.08997', 'arXiv:2309.08997', ''),
 ('thomas2025', 'Thomas, Montalvo and Walton', 'Monocular Height Estimation from Crater Shadows',
  'Lunar and Planetary Science Conference 2025, abstract 2453', '', ''),
 ('stoken2023', 'Stoken and others', 'Detecting Lunar Boulders from Their Shadows',
  'Lunar and Planetary Science Conference 2023, abstract 2663', '', ''),
 ('lunanet2020', 'Downes, Steiner and How', 'LunaNet: A Lunar Terrain Image Detector',
  'AIAA SciTech Forum, 2020', '10.2514/6.2020-1838', ''),
 ('lucid2026', 'Inal, Navard and Yilmaz', 'LUCID: A Lunar Captioning and VQA Dataset',
  'arXiv:2603.24696', 'arXiv:2603.24696', ''),
 ('kolvenbach2017', 'H. Kolvenbach, M. Breitenstein, C. Gehring and M. Hutter', 'Scalability Analysis of Legged Robots for Space Exploration',
  '68th International Astronautical Congress, IAC-17-17.D3.3.5, 2017', '10.3929/ethz-b-000183684', ''),
 ('gianoglou2022', 'Gianoglou and others', 'SpaceBok: A Legged Rover for Planetary Exploration',
  'Field Robotics, 2022', '10.55417/fr.2022030', ''),
 ('carla2026', 'CARLA', 'CARLA 1.0 Release Notes',
  '17 November 2026', '', 'carla.org'),
 ('isaaclab2025', 'Mittal and others', 'Isaac Lab: A GPU-Accelerated Simulation Framework for Multi-Modal Robot Learning',
  'arXiv:2511.04831', 'arXiv:2511.04831', ''),
 ('nasaDust', 'NASA', 'The Lunar Dust Challenge',
  '', '', 'ntrs.nasa.gov'),
 ('nasastd1008', 'NASA', 'NASA-STD-1008: Lunar Dust Effects on Spacecraft',
  '2021', '', 'standards.nasa.gov'),
 ('deepmoon', 'Authors of DeepMoon', 'DeepMoon and the LROC Crater Catalogue',
  '', '', 'github.com/silburt/DeepMoon'),
 ('vla2026', 'Authors of the VLA latency study', 'How Fast Can I Run My VLA? Demystifying VLA Inference Latency',
  'arXiv:2602.18397', 'arXiv:2602.18397', ''),
 ('voxel51', 'Voxel51', 'VLA Models Compared: OpenVLA, pi0, GR00T, SmolVLA and more',
  '', '', 'voxel51.com'),
 ('nasaBestMobility', 'NASA', 'Rover Mobility Best Practices',
  '', '', 'ntrs.nasa.gov'),
]

def build_bibliography():
    out = []
    out.append(BS + 'begin{thebibliography}{99}')
    out.append(BS + 'small')
    for key, author, title, venue, doi, note in ENTRIES:
        bits = [author + ', ' + title]
        if venue:
            bits.append(venue)
        bits.append('.')
        line = ' '.join(bits)
        if doi:
            line += ' doi:' + doi + '.'
        if note:
            line += ' ' + note + '.'
        out.append(BS + 'bibitem{' + key + '} ' + line)
    out.append(BS + 'end{thebibliography}')
    return out

p = pathlib.Path('source/backmatter.tex')
lines = p.read_text(encoding='utf-8').split('\n')

# locate the reference list: from the \begin{list} to its \end{list}
start = next(i for i, ln in enumerate(lines) if 'begin{list}' in ln)
end = next(i for i, ln in enumerate(lines) if 'end{list}' in ln)
print('replacing reference list lines', start + 1, 'to', end + 1)
new = build_bibliography()
lines[start:end + 1] = new
p.write_text('\n'.join(lines), encoding='utf-8')
print('bibliography entries:', len(ENTRIES))
