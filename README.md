# Source data for a MoS₂–Lys fiber humidity sensor

**Cascaded High-Humidity Response Amplification in a Lysine-Treated MoS₂ Quantum-Correlated Fiber Sensor**

This repository links numerical measurements, microscopy and simulation outputs to the figures in the revised manuscript and its Supporting Information. MoS₂–Lys denotes lysine-treated MoS₂. The sensor uses a single-mode–no-core–single-mode (SNS) fiber structure. The optical readout uses intensity-correlated twin beams and a classical comparison source.

## What does analyze.py do?

[analyze.py](analyze.py) is an optional Python script for independently checking the optical results from the recorded data. It reads **25 of the 30 CSV files** in [optics.zip](optics.zip) and prints the results to the terminal. It runs offline, uses only the Python standard library and leaves the measurements unchanged. The four source spectra and the switching trace are provided for inspection. The script does not load the microscopy or field files or run COMSOL.

1. Download [optics.zip](optics.zip) and [analyze.py](analyze.py). Extract the archive so the folder named `optics/` is directly beside the script.
2. From that directory, run `python analyze.py` with Python 3.9 or later. No package installation is needed.
3. Compare the output with the examples below. The full file-by-file guide identifies exactly which input goes into each calculation.

| Output | Calculation and check |
| --- | --- |
| Fig. 5 and Table S1 | Read the six spectra at 1533.08 nm, using linear interpolation in dB where necessary. Compute the mean and sample SD for each sweep direction. The mean at 80% RH on increasing humidity is −5.325 dB. |
| Fig. S10 and Tables S4, S6 | Apply the loss models to the three increasing sweeps at a fixed gain of 60. For the first sweep the two-arm result decreases from 15.44 to 13.07 dB between 80% and 90% RH. These are predictions, not measured DIDS. |
| Figs. 7 and 8 | Compare intensity-difference noise powers for the two sources. At fixed reference attenuation the 80% to 90% RH changes are −23.96 dB for the twin beams and −8.51 dB for the classical source, before normalization. |
| Fig. S6c,d | Average power in linear units, then convert the ratio to dB (−3.17 dB). Fit a line to the 21 shot-noise calibration pairs (R² = 0.99884). |
| Figs. S7 and S11 | Calculate the day-to-day response spans and read the temperature sweeps at the operating wavelength. The spans on days 1 and 7 are 4.733 and 3.914 dB. |

## How the 19 files are organized

| Download | Purpose |
| --- | --- |
| [README.md](README.md) | This guide. Figure numbers follow the revised manuscript. S denotes the Supporting Information. |
| [analyze.py](analyze.py) | Read-only calculations using the optical measurements. |
| [inventory.csv](inventory.csv) | All 76 archive members: file path, byte count, digest, figure or table, contents, units and use in the script. Three members are local README files and 73 are data files. |
| [SHA256SUMS.txt](SHA256SUMS.txt) | File integrity checks for the 15 downloads in ZIP format, the script and the inventory. |
| [optics.zip](optics.zip) | Wavelength scans, three sets of RH cycles, noise powers, time traces and calibration pairs. |
| [materials.zip](materials.zip) | SEM images, XRD and FTIR data, an area EDS spectrum and the coating thickness calibration. |
| [simulation.zip](simulation.zip) | Simulation parameters, refractive-index sweeps, mesh tests and numerical results. |
| Six Fig06ad_coated archives | Optional coated-fiber field at 1533.08 nm. See the exact names and node ranges below. |
| Six FigS05ab_bare archives | Optional air-reference field at 1533.08 nm, separately numbered in the same order. |

Each main archive contains a README describing columns, units and measurement conditions. For a full field, extract its six numbered archives into the same directory as `simulation.zip`. Each archive holds one independently compressed CSV part. The example in `simulation/README.md` combines the parts in order, with one header and 2,799,893 numerical rows per field. The large fields are not needed to run the optical analysis.

[Inventory](inventory.csv) lists extracted files, byte counts and SHA-256 digests. [Checksums](SHA256SUMS.txt) covers the downloadable archives, inventory and analysis script. To check a full download, run `sha256sum -c SHA256SUMS.txt` in the repository directory.

## Scope of the records

- The humidity values identify measurement settings. Continuous RH logs and synchronized signal and idler powers at each setting are not included. The signal and idler spectra describe the source.
- Fig. S6c records electronic noise versus time, not a frequency spectrum. The calibration data in Fig. S6d are total optical power and noise power in linear units.
- The fixed-reference noise readings in Fig. 8a,b allow a direct comparison of the two sources. Their difference does not give the shot-noise-normalized degree of intensity-difference squeezing (DIDS) in Fig. 8c,d. Point-by-point shot-noise references for those sweeps are unavailable. No plot-digitized substitutes are supplied.
- The calculations use a fixed gain setting of 60. Predictions are distinct from measured data. The simulation files are model inputs and exported results, not a native COMSOL project.
- Only data that could be matched to the reported measurements or calculations are included. The materials archive does not include XPS spectra or raw elemental count maps. Numeric exports preserve the recorded values, including missing cells where applicable.

## File-by-file guide

The three main archives each contain a README and the files listed below. Paths in the tables are relative to the named folder. The last column indicates whether the optical analysis script reads a file. The [inventory](inventory.csv) gives full paths, sizes, checksums and the calculation performed for each input.

### Optical measurements (optics.zip)

| File in `optics/` | Figure or table | Contents | Units or notes | Read by script |
| --- | --- | --- | --- | --- |
| `Fig04b_pump.csv` | Fig. 4b | Pump spectrum | 2,501 points; nm, dB | No |
| `Fig04c_seed.csv` | Fig. 4c | Seed spectrum | 2,501 points; nm, dB | No |
| `Fig04d_idler.csv` | Fig. 4d | Idler spectrum | 2,501 points; nm, dB | No |
| `Fig04e_signal.csv` | Fig. 4e | Signal spectrum | 2,501 points; nm, dB | No |
| `Fig05ab_up_cycle2_RH30-90.csv` | Fig. 5a,b; Table S1 | Increasing RH, cycle 2: transmission spectra | nm, dB; 30-90% RH; blank tail retained | Yes |
| `Fig05b_down_cycle1_RH30-90.csv` | Fig. 5b; Table S1 | Decreasing RH, cycle 1: transmission spectra | nm, dB; 30-90% RH | Yes |
| `Fig05b_down_cycle2_RH30-90.csv` | Fig. 5b; Table S1 | Decreasing RH, cycle 2: transmission spectra | nm, dB; 30-90% RH | Yes |
| `Fig05b_down_cycle3_RH30-90.csv` | Fig. 5b; Table S1 | Decreasing RH, cycle 3: transmission spectra | nm, dB; 30-90% RH | Yes |
| `Fig05b_up_cycle1_RH30-90.csv` | Fig. 5b; Table S1 | Increasing RH, cycle 1: transmission spectra | nm, dB; 30-90% RH | Yes |
| `Fig05b_up_cycle3_RH30-90.csv` | Fig. 5b; Table S1 | Increasing RH, cycle 3: transmission spectra | nm, dB; 30-90% RH | Yes |
| `Fig07a_c_increasing_RH.csv` | Fig. 7a,c | Reference adjusted at each RH, increasing sweep | RH (%), two noise powers (dBm), DIDS (dB) | Yes |
| `Fig07b_d_decreasing_RH.csv` | Fig. 7b,d | Reference adjusted at each RH, decreasing sweep | RH (%), two noise powers (dBm), DIDS (dB) | Yes |
| `Fig08a_increasing_RH.csv` | Fig. 8a | Fixed reference attenuation, increasing sweep | RH (%), two noise powers (dBm) | Yes |
| `Fig08b_decreasing_RH.csv` | Fig. 8b | Fixed reference attenuation, decreasing sweep | RH (%), two noise powers (dBm) | Yes |
| `Fig09a_switching_0-80s.csv` | Fig. 9a | Switching trace | 1,001 points; s, dB | No |
| `FigS06c_noise_time_traces.csv` | Fig. S6c | Intensity-difference, shot and electronic noise | Time (ms), power (dBm) | Yes |
| `FigS06d_SQL_calibration.csv` | Fig. S6d | Shot-noise calibration | 21 pairs; optical power (uW), noise power (mW) | Yes |
| `FigS07_days_1_3_5_7_1533p08nm.csv` | Fig. S7 | Transmission on days 1, 3, 5 and 7 | 1533.08 nm; dB at 30-80% RH | Yes |
| `FigS11_WC_intermediate_22C.csv` | Fig. S11b,d; Table S8 | Intermediate inlet humidity, 22 deg C | Transmission spectrum; nm, dB | Yes |
| `FigS11_WC_intermediate_30C.csv` | Fig. S11b,d; Table S8 | Intermediate inlet humidity, 30 deg C | Transmission spectrum; nm, dB | Yes |
| `FigS11_WC_intermediate_35C.csv` | Fig. S11b,d; Table S8 | Intermediate inlet humidity, 35 deg C | Transmission spectrum; nm, dB | Yes |
| `FigS11_WC_intermediate_40C.csv` | Fig. S11b,d; Table S8 | Intermediate inlet humidity, 40 deg C | Transmission spectrum; nm, dB | Yes |
| `FigS11_WD_low_22C.csv` | Fig. S11a,d; Table S8 | Low inlet humidity, 22 deg C | Transmission spectrum; nm, dB | Yes |
| `FigS11_WD_low_30C.csv` | Fig. S11a,d; Table S8 | Low inlet humidity, 30 deg C | Transmission spectrum; nm, dB | Yes |
| `FigS11_WD_low_35C.csv` | Fig. S11a,d; Table S8 | Low inlet humidity, 35 deg C | Transmission spectrum; nm, dB | Yes |
| `FigS11_WD_low_40C.csv` | Fig. S11a,d; Table S8 | Low inlet humidity, 40 deg C | Transmission spectrum; nm, dB | Yes |
| `FigS11_WG_high_22C.csv` | Fig. S11c,d; Table S8 | High inlet humidity, 22 deg C | Transmission spectrum; nm, dB | Yes |
| `FigS11_WG_high_30C.csv` | Fig. S11c,d; Table S8 | High inlet humidity, 30 deg C | Transmission spectrum; nm, dB | Yes |
| `FigS11_WG_high_35C.csv` | Fig. S11c,d; Table S8 | High inlet humidity, 35 deg C | Transmission spectrum; nm, dB | Yes |
| `FigS11_WG_high_40C.csv` | Fig. S11c,d; Table S8 | High inlet humidity, 40 deg C | Transmission spectrum; nm, dB | Yes |
| `README.md` | Optics | Optical data guide | Definitions, units and interpolation | No |

### Material characterization (materials.zip)

| File in `materials/` | Figure or table | Contents | Units or notes | Read by script |
| --- | --- | --- | --- | --- |
| `Fig01_Microscopy/Fig01f_coated_fiber_SEM.tif` | Fig. 1f | Coated fiber SEM image | Full frame; indexed palette | No |
| `Fig03_XRD_FTIR/Fig03a_XRD_scan1_pristine_MoS2.csv` | Fig. 3a | XRD of pristine MoS2 | 2-theta (deg); relative, background-corrected and smoothed intensity | No |
| `Fig03_XRD_FTIR/Fig03a_XRD_scan2_MoS2_Lys.csv` | Fig. 3a | XRD of lysine-treated MoS2 | 2-theta (deg); relative, background-corrected and smoothed intensity | No |
| `Fig03_XRD_FTIR/Fig03b_FTIR_scan1_MoS2_Lys.csv` | Fig. 3b | FTIR of lysine-treated MoS2 | Wavenumber (cm^-1); original and processed transmittance (%) | No |
| `Fig03_XRD_FTIR/Fig03b_FTIR_scan2_pristine_MoS2.csv` | Fig. 3b | FTIR of pristine MoS2 | Wavenumber (cm^-1); original and processed transmittance (%) | No |
| `FigS01_Fiber_SEM/S1a_SEM.tif` | Fig. S1a | Fiber SEM, approximately 50,000x | 16-bit; 5 kV | No |
| `FigS01_Fiber_SEM/S1b_SEM.tif` | Fig. S1b | Fiber SEM, approximately 20,000x | 16-bit; 5 kV | No |
| `FigS01_Fiber_SEM/S1c_SEM.tif` | Fig. S1c | Fiber SEM, approximately 10,000x | 16-bit; 5 kV | No |
| `FigS01_Fiber_SEM/S1d_SEM.tif` | Fig. S1d | Fiber SEM, approximately 5,000x | 16-bit; 5 kV | No |
| `FigS01_Fiber_SEM/S1e_SEM.tif` | Fig. S1e | Fiber SEM, approximately 1,000x | 16-bit; 5 kV | No |
| `FigS01_Fiber_SEM/S1f_SEM.tif` | Fig. S1f | Fiber SEM, approximately 49,984x | 16-bit; 5 kV | No |
| `FigS01_Fiber_SEM/S1g_SEM.tif` | Fig. S1g | Fiber SEM, approximately 20,000x | 16-bit; 5 kV | No |
| `FigS01_Fiber_SEM/S1h_SEM.tif` | Fig. S1h | Fiber SEM, approximately 10,000x | 16-bit; 5 kV | No |
| `FigS01_Fiber_SEM/S1i_SEM.tif` | Fig. S1i | Fiber SEM, approximately 5,000x | 16-bit; 5 kV | No |
| `FigS01_Fiber_SEM/S1j_SEM.tif` | Fig. S1j | Fiber SEM, approximately 1,000x | 16-bit; 5 kV | No |
| `FigS01_Fiber_SEM/S1k_SEM.tif` | Fig. S1k | Fiber SEM, approximately 500x | 16-bit; 5 kV | No |
| `FigS01_Fiber_SEM/SEM_acquisition.csv` | Fig. S1a-k | SEM acquisition settings | Pixel size (nm), magnification, detector, voltage (kV) | No |
| `FigS02_Fiber_EDS/FigS02b_fieldB_area87.csv` | Fig. S2b | Field B, area 87: EDS spectrum | 4,096 channels; eV, counts | No |
| `FigS02_Fiber_EDS/FigS02b_fieldB_SEM.jpg` | Fig. S2b | Field B: SEM image for area 87 | Same location as the EDS spectrum | No |
| `FigS09_Coating_thickness/FigS09_01_full.jpg` | Fig. S9 | Full SEM frame for thickness calibration | 10 um scale bar | No |
| `FigS09_Coating_thickness/FigS09_02_view.jpg` | Fig. S9 | Rotated detail of the same frame | View used for thickness annotation | No |
| `FigS09_Coating_thickness/FigS09_scale.csv` | Fig. S9 | Scale and guide positions | Pixels and um; nominal thickness 0.5 um | No |
| `README.md` | Materials | Characterization guide | Scan assignments, processing and scale | No |

### Simulation results and parameters (simulation.zip)

| File in `simulation/` | Figure or table | Contents | Units or notes | Read by script |
| --- | --- | --- | --- | --- |
| `Fig06b_real_index_5x19.csv` | Fig. 6b | Real refractive index sweep | 5 cases x 19 wavelengths; nm, W/m, dB | No |
| `Fig06c_extinction_5x19.csv` | Fig. 6c | Extinction coefficient sweep | 5 cases x 19 wavelengths; nm, W/m, dB | No |
| `FigS04_model_inputs.csv` | Fig. S4 | Model parameters for the short coated fiber | Geometry, excitation and optical constants | No |
| `FigS08_84_runs_and_checks.csv` | Fig. S8 | 84 runs and power-balance checks | Includes 12 exceeding the 1% threshold | No |
| `FigS12a_field_1533p08nm.npz` | Fig. S12a | Sampled field at 1533.08 nm, run Bhi | x0, y0 (um); Bhi0 (V^2/m^2), 131 x 751 | No |
| `FigS12bc_spectral_points.csv` | Fig. S12b,c | 24 direct solutions, including 1533.08 nm | 4 configurations x 6 wavelengths; nm, dB, flux error (%) | No |
| `FigS12d_pore_filling.csv` | Fig. S12d | Pore filling at two fiber lengths | Filling fractions 0, 0.5, 1; not RH | No |
| `README.md` | Simulation | Model and field guide | Includes code for merging the field parts | No |
| `SI_S14_mesh_refinement_1510nm.csv` | SI p. S14 | Two meshes at 1510 nm, n = 2.6873 | Transmission (dB), residual (W/m and %) | No |
| `TableS03_0p5um_one_vs_15_segments.csv` | Table S3 | One versus 15 coated sections, 0.5 um thickness | Scalar model; Gaussian overlap and change (dB) | No |

### Full fields at 1533.08 nm

These optional files are independent of the optical analysis script. Each row contains two coordinates (µm), field magnitude (V/m) and axial flux density (W/m²). Node numbers below give the original row order, starting at 1. See the README inside simulation.zip for the merge procedure.

| Archive | Extracted file under `simulation/` | Figure | Field and node range |
| --- | --- | --- | --- |
| [Fig06ad_coated_part_01.zip](Fig06ad_coated_part_01.zip) | `Fig06ad_coated_field_1533p08nm/part_01.csv.gz` | Fig. 6a,d | Coated fiber, nodes 1 to 470,000 |
| [Fig06ad_coated_part_02.zip](Fig06ad_coated_part_02.zip) | `Fig06ad_coated_field_1533p08nm/part_02.csv.gz` | Fig. 6a,d | Coated fiber, nodes 470,001 to 940,000 |
| [Fig06ad_coated_part_03.zip](Fig06ad_coated_part_03.zip) | `Fig06ad_coated_field_1533p08nm/part_03.csv.gz` | Fig. 6a,d | Coated fiber, nodes 940,001 to 1,410,000 |
| [Fig06ad_coated_part_04.zip](Fig06ad_coated_part_04.zip) | `Fig06ad_coated_field_1533p08nm/part_04.csv.gz` | Fig. 6a,d | Coated fiber, nodes 1,410,001 to 1,880,000 |
| [Fig06ad_coated_part_05.zip](Fig06ad_coated_part_05.zip) | `Fig06ad_coated_field_1533p08nm/part_05.csv.gz` | Fig. 6a,d | Coated fiber, nodes 1,880,001 to 2,350,000 |
| [Fig06ad_coated_part_06.zip](Fig06ad_coated_part_06.zip) | `Fig06ad_coated_field_1533p08nm/part_06.csv.gz` | Fig. 6a,d | Coated fiber, nodes 2,350,001 to 2,799,893 |
| [FigS05ab_bare_part_01.zip](FigS05ab_bare_part_01.zip) | `FigS05ab_bare_field_1533p08nm/part_01.csv.gz` | Fig. S5a,b | Air reference, nodes 1 to 470,000 |
| [FigS05ab_bare_part_02.zip](FigS05ab_bare_part_02.zip) | `FigS05ab_bare_field_1533p08nm/part_02.csv.gz` | Fig. S5a,b | Air reference, nodes 470,001 to 940,000 |
| [FigS05ab_bare_part_03.zip](FigS05ab_bare_part_03.zip) | `FigS05ab_bare_field_1533p08nm/part_03.csv.gz` | Fig. S5a,b | Air reference, nodes 940,001 to 1,410,000 |
| [FigS05ab_bare_part_04.zip](FigS05ab_bare_part_04.zip) | `FigS05ab_bare_field_1533p08nm/part_04.csv.gz` | Fig. S5a,b | Air reference, nodes 1,410,001 to 1,880,000 |
| [FigS05ab_bare_part_05.zip](FigS05ab_bare_part_05.zip) | `FigS05ab_bare_field_1533p08nm/part_05.csv.gz` | Fig. S5a,b | Air reference, nodes 1,880,001 to 2,350,000 |
| [FigS05ab_bare_part_06.zip](FigS05ab_bare_part_06.zip) | `FigS05ab_bare_field_1533p08nm/part_06.csv.gz` | Fig. S5a,b | Air reference, nodes 2,350,001 to 2,799,893 |
