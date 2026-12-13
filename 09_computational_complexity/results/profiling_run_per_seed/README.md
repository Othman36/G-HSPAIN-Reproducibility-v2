# Per-seed outputs of the profiling notebook (differs from the values reported in the manuscript)

Per-seed parameters, fvcore FLOPs, operator-aware FLOPs and latency from a separate profiling run on a Tesla T4.
Parameters and fvcore supported-operator FLOPs match the manuscript (Section 6.9). The operator-aware arithmetic
estimate (430.753 / 441.132 MFLOPs) and the latency overheads (309 % and 33 % on AHCD) differ from the reported run
(430.459 / 440.736 MFLOPs; 322.64 % and 27.07 %), whose summary is `../latency_summary_reported_in_manuscript.csv`.
Latency is hardware- and session-dependent; see `../../../docs/KNOWN_DISCREPANCIES.md`.
