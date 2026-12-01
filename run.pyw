"""Entry point used by HeliosPlantStudio.exe (Windows) or `python run.pyw` (any OS)."""
import os
import sys
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

if os.name == "nt":
    root = os.path.dirname(sys.executable)
    for d in (root, os.path.join(root, "Library", "bin"), os.path.join(root, "DLLs")):
        if os.path.isdir(d):
            try:
                os.add_dll_directory(d)
            except Exception:
                pass


def _log_path():
    base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
    d = os.path.join(base, "HeliosPlantStudio")
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, "error_log.txt")


def selftest():
    """Console check: loads PyHelios, builds a tiny scene and runs every model once."""
    import time
    print("Helios Plant Studio self-test\n")
    import pyhelios
    from pyhelios.plugins import get_plugin_info
    info = get_plugin_info()
    print("PyHelios", pyhelios.__version__, "| native library loaded:", not info.get("is_mock"))
    from helios_studio.engine import HeliosEngine
    e = HeliosEngine(log=print)
    st = e.plugin_status()
    print("Plugins:", ", ".join(f"{k}={'yes' if v else 'NO'}" for k, v in st.items()))
    e.add_ground(1, 1, 4, 4)
    e.add_library_plants("bean", 1, 1, 0.5, 0.5, 20)
    sun = e.compute_sun(35.42, 136.76, 9, 2026, 7, 15, 12, 0, 28, 0.6, 101.3, 0.05)
    print(f"Sun elevation {sun['elevation']:.1f} deg, PAR {sun['par']:.0f} W/m2")
    ok = True
    try:
        t = time.time()
        fd = sun["diffuse_fraction"]
        p = dict(sun_dir=sun["direction"], par_direct=sun["par"] * (1 - fd), par_diffuse=sun["par"] * fd,
                 nir_direct=sun["nir"] * (1 - fd), nir_diffuse=sun["nir"] * fd, lw_sky=sun["lw"], longwave=True,
                 direct_rays=20, diffuse_rays=20, scattering=1, leaf_rho_par=0.1, leaf_tau_par=0.05,
                 leaf_rho_nir=0.45, leaf_tau_nir=0.4, ground_rho_par=0.1, ground_rho_nir=0.25,
                 other_rho_par=0.15, other_rho_nir=0.3, emissivity=0.95, air_temp_c=28)
        e.run_radiation(p)
        print(f"Radiation OK ({time.time() - t:.1f} s)")
        q = dict(air_temp_c=28, rh=0.6, wind=1.5, pressure_kpa=101.3, co2=420, photo_type="C3",
                 photo_species="CommonBean", stomata_mode="bmf", stomata_species="Bean", gs_constant=0.25,
                 leaf_length=0.05, iterations=1)
        s = e.run_physiology(q)
        print("Leaf photosynthesis (mean):", round(s["net_photosynthesis"]["leaves"]["area_mean"], 2), "umol/m2/s")
    except Exception as ex:
        ok = False
        print("\nPROBLEM:", ex)
        print("The light simulation needs a GPU driver with Vulkan support (or NVIDIA OptiX).")
    print("\nSELF-TEST", "PASSED" if ok else "FINISHED WITH PROBLEMS")
    return 0 if ok else 2


def main():
    if "--selftest" in sys.argv:
        code = 1
        try:
            code = selftest()
        except Exception:
            traceback.print_exc()
        if os.name == "nt" and "--nopause" not in sys.argv:
            input("\nPress Enter to close...")
        return code
    try:
        from helios_studio.gui import main as gui_main
        return gui_main()
    except Exception:
        msg = traceback.format_exc()
        try:
            with open(_log_path(), "a", encoding="utf-8") as f:
                f.write("\n===== startup failure\n" + msg)
        except Exception:
            pass
        if os.name == "nt":
            import ctypes
            ctypes.windll.user32.MessageBoxW(None, "Helios Plant Studio could not start.\n\n" + msg[-1500:] +
                                             "\n\nDetails were saved to " + _log_path(),
                                             "Helios Plant Studio", 0x10)
        else:
            print(msg, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
