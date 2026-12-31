"""Choose a local Cycles device without changing saved Blender preferences."""
import bpy
import sys


def configure_device(scene):
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    backends = ("OPTIX", "HIP", "METAL", "CUDA", "ONEAPI")
    choice = "AUTO"
    if "--device" in args:
        i = args.index("--device") + 1
        choice = args[i].upper() if i < len(args) else ""
    if choice not in ("AUTO", "CPU", *backends):
        raise ValueError("--device expects AUTO, CPU, or " + ", ".join(backends))

    prefs = bpy.context.preferences.addons["cycles"].preferences
    if choice != "CPU":
        for backend in backends if choice == "AUTO" else (choice,):
            try:
                prefs.compute_device_type = backend
                prefs.refresh_devices()
            except (TypeError, ValueError, RuntimeError):
                continue
            devices = [d for d in prefs.devices if d.type == backend]
            if not devices:
                continue
            for device in prefs.devices:
                device.use = device.type == backend
            scene.cycles.device = "GPU"
            print("[cycles]", backend, [d.name for d in devices], flush=True)
            return backend
    if choice not in ("CPU", "AUTO"):
        raise RuntimeError(f"Cycles device {choice} is unavailable. Try --device CPU.")
    scene.cycles.device = "CPU"
    print("[cycles] CPU", flush=True)
    return "CPU"
