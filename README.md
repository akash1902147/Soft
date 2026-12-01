# Helios Plant Studio

Free, no-code Windows desktop app for 3D plant and environment simulation with
[PyHelios](https://github.com/PlantSimulationLab/PyHelios).

**Unofficial.** Not made, endorsed or supported by the Plant Simulation Lab. All
simulation science comes from PyHelios (MIT) and Helios (LGPL-2.1) by Brian Bailey
and the Plant Simulation Lab, UC Davis.

- Download: see **Releases** (Windows installer).
- How to use: [INSTALL_GUIDE.md](INSTALL_GUIDE.md)
- Build: `.github/workflows/windows-build.yml` builds the installer on a Windows
  runner, installs it silently, runs a self-test and GUI smoke test, and publishes a Release.
- Run from source on any OS: `pip install -r requirements.txt && python run.pyw`
