# Helios Plant Studio 1.0.0: install and use guide

Helios Plant Studio is a free Windows desktop app for 3D plant and environment simulation with **PyHelios**, with no coding needed. You fill in forms and press buttons; the app runs PyHelios for you and shows the results in an interactive 3D view.

> **Unofficial app.** Helios Plant Studio is not made, endorsed or supported by the Plant Simulation Lab. All the simulation science comes from [PyHelios](https://github.com/PlantSimulationLab/PyHelios) (MIT License) and [Helios](https://github.com/PlantSimulationLab/Helios) (LGPL-2.1) by Brian Bailey and the Plant Simulation Lab, UC Davis. Please cite their publications when you use results.

## 1. What you need

| | |
|---|---|
| Windows | Windows 10 (version 1903 or newer) or Windows 11, 64-bit |
| Disk space | about 850 MB |
| Memory | 8 GB RAM or more recommended |
| Graphics card | Needed for the **light (radiation) simulation**. It works with any recent NVIDIA, AMD or Intel graphics card that has an up-to-date driver (it uses Vulkan, or NVIDIA OptiX on NVIDIA cards). Everything else works without one. |
| Admin rights | Not needed |

## 2. Install

1. Download **`HeliosPlantStudio-1.0.0-Setup-Windows-x64.exe`** (about 200 MB).
2. Double-click it.
3. Windows may show a blue **"Windows protected your PC"** box, because the installer is not code-signed. Click **More info**, then **Run anyway**.
4. Click **Next**, accept the licence, keep the suggested folder, and click **Install**. It takes 1 to 3 minutes.
5. Tick **Start Helios Plant Studio now** and click **Finish**.

You will find the app in the **Start menu → Helios Plant Studio**, plus a desktop icon.

**Uninstall:** Windows Settings → Apps → *Helios Plant Studio* → Uninstall, or Start menu → Helios Plant Studio → *Uninstall*.

## 3. First check (recommended, 1 minute)

Start menu → Helios Plant Studio → **Helios Plant Studio self-test**. A black window builds a small bean plant, runs light, energy balance and photosynthesis once, and ends with **SELF-TEST PASSED**. If it shows a problem with the light simulation, update your graphics driver from the NVIDIA, AMD or Intel website and try again.

## 4. Your first simulation (5 minutes)

The left side has six numbered tabs. Work from top to bottom:

1. **Scene**: click **Add ground**. Under *Crop / plant from the Helios plant library*, pick a plant (for example *Bean*, *Rice*, *Wheat*, *Maize*, *Tomato*, *Soybean*), set rows, plants per row, spacing and age, and click **Add plants**. The 3D view on the right shows the canopy and the leaf area index (LAI).
2. **Grow**: optionally let the plants grow for more days. The table shows each plant's age, height and leaf area.
3. **Sun & weather**: enter your location (default is Gifu, Japan), date, time, air temperature, humidity, wind and CO₂. Click **Calculate sun position and light** to see sun angle and clear-sky PAR. You can also type in your own measured light values.
4. **Light (radiation)**: ray-traced light absorption on every leaf. Adjust leaf and soil reflectance if you have measured values.
5. **Leaf physiology**: choose the photosynthesis model (C3 or C4, with a parameter set such as *CommonBean* or *Maize_Massad2007*) and the stomatal model.
6. **Results & export**: colour the 3D view by absorbed PAR, leaf temperature, transpiration, stomatal conductance or net photosynthesis, and see a summary table.

The quickest way: after step 1, press **▶ Run full simulation** in the top toolbar. It runs steps 3 to 5 in one go and opens the results.

**3D view controls:** left-drag to rotate, mouse wheel to zoom, Shift + drag (or middle-drag) to pan. The toolbar has *Isometric*, *Top* and *Side* views.

**Saving your work**
- *Results per surface (CSV for Excel)*: one row per leaf or soil patch, with area, orientation and all results.
- *3D geometry*: `.obj`, `.ply` or Helios `.xml`, which you can open in other 3D tools or reload later.
- *Picture of the 3D view*: high-resolution PNG for slides and papers.
- *Save settings / Load settings* (toolbar): stores all form values in a `.json` file so you can repeat an experiment exactly.

## 5. What is included

| PyHelios feature | In the app |
|---|---|
| Plant architecture (32 library crops, trees and weeds), growth over time | Tab 1 and Tab 2 |
| Weber-Penn procedural trees (almond, apple, avocado, lemon, olive, orange, peach, pistachio, walnut) | Tab 1 |
| Import of your own 3D models (.ply, .obj, Helios .xml) | Tab 1 |
| Solar position and clear-sky solar radiation | Tab 3 |
| Radiation model: PAR, NIR and thermal bands with scattering | Tab 4 |
| Boundary-layer conductance, stomatal conductance (BMF model), energy balance | Tab 5 |
| Photosynthesis: C3 Farquhar (19 species) and C4 von Caemmerer (4 parameter sets) | Tab 5 |
| Results maps, summary statistics, CSV, OBJ, PLY, XML and PNG export | Tab 6 |

Not included in this version: LiDAR and camera simulation, plant hydraulics, soil water transport, parameter optimisation, and editing individual plant parameters. Those PyHelios features still need Python code.

## 6. Speed tips

- Start small: 1 to 9 plants. Trees and old plants have tens of thousands of leaf surfaces.
- More rays gives smoother light results but takes longer. In our tests, with no graphics card at all (software-only Vulkan), a 9-plant bean canopy took about 1.5 minutes with 30/60 rays and about 4.5 minutes with the default 100/300 rays. A real graphics card should be much faster, but this has not been measured yet.
- For quick trials, lower the rays to 30 direct and 60 diffuse. Raise them for final results.

## 7. If something goes wrong

- **"Light simulation failed"**: update the graphics driver (NVIDIA, AMD or Intel website), restart the PC, and run the self-test again. Remote Desktop sessions and some virtual machines have no GPU access, so the light step will not work there.
- **The 3D view is blank or the app closes at start**: update the graphics driver. The 3D view needs OpenGL 3.2 or newer.
- **Error details** are saved in `%LOCALAPPDATA%\HeliosPlantStudio\error_log.txt` (paste that into the Explorer address bar). Please send this file when reporting a problem.
- **Antivirus warning**: the installer is not code-signed, and some antivirus programs are wary of unsigned installers. You can check that your download is intact by comparing its SHA-256 with `SHA256SUMS.txt` (PowerShell: `Get-FileHash .\HeliosPlantStudio-1.0.0-Setup-Windows-x64.exe`).

## 8. Credits and licences

- PyHelios © 2025 Brian Bailey, MIT License. Helios core © Plant Simulation Lab, UC Davis, LGPL-2.1-or-later.
- Bundled: Python 3.12, Qt 6 / PySide6 (LGPL-3.0), VTK and PyVista (BSD/MIT), NumPy, Matplotlib and others.
- Full licence texts are installed in the `licenses` folder, and in Start menu → Helios Plant Studio → *Licences and credits*.
