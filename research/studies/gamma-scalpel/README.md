# Gamma Scalpel studies

Gamma Scalpel evaluates EEG artifact screening against recorded peripheral activity and signal preservation at equal retained duration.

## Methods paper v1.2

The paper adds a recorded 40 Hz audiovisual-flicker evaluation to the EESM19/Cardiff benchmark, with a three-person MultiModal Vigilance supplement. The primary flicker EEG comparison includes 68 usable participants, including 24 in the 40 Hz arm. Primary EEG and matched EEG/eye analyses retain their separate support.

Neither finer Gamma score established a joint benefit over broad Gamma in recorded-response preservation and measured eye activity. The evaluation reports both response strength and time-standardized total response. The small MMV pilot supports an 8–11 Hz fundamental response and leaves gamma-preservation validation open.

The publication package contains the manuscript, supplement, figures, tables, code, frozen models, source inventories, notices and verification records. Raw Flicker and MMV downloads are acquired separately. Use the package's `SHA256SUMS.txt` and reproduction instructions. [Publication and downloads](https://github.com/hbanks87/praycg-open/releases/tag/gamma-scalpel-methods-v1.2-20261125)

Original benchmark code is MIT licensed. The manuscript and original figures are CC BY 4.0. Datasets and upstream software retain their own terms. Cite Banks, H. (2026), *EEG artifact screening across datasets using peripheral recordings and gamma response preservation*, version 1.2. AI-assisted implementation and drafting are disclosed in the deposit. [Paper and licensing record](https://github.com/hbanks87/praycg-open/releases/tag/gamma-scalpel-methods-v1.2-20261125)

## Later development

The completed November 28 separate-risk comparison retained 283 versus 275 planted 38.75 Hz bursts in EESM19, while 53.75 Hz retention fell from 299 to 290, across 390 assigned bursts per frequency and nine participants. The MMV comparison retained more bursts at both frequencies, while measured muscle exposure and amplitude preservation remained mixed. This is development evidence, with participant-separated fitting and substantial prior exposure to evaluation recordings.

The [Gamma Scalpel topic](../../theory/gamma-scalpel/README.md) tracks the research question and current interpretation. The [Workbench endpoint map](../../algorithms/public-alpha-11-13.md) identifies the shipped worker and its measured-reference requirements.
