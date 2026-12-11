"""Export Matplotlib graphics with embedded Type 1 fonts and a PNG preview."""
import ctypes
import ctypes.util
from pathlib import Path
import os
import shutil
import subprocess
import tempfile

import matplotlib as mpl


def set_style():
    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Nimbus Sans", "Helvetica", "Arial"],
        "pdf.use14corefonts": True,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.unicode_minus": False,
        "axes.linewidth": 0.7,
        "font.size": 9,
    })


def embed_fonts(source, destination):
    args = ["gs", "-q", "-dBATCH", "-dNOPAUSE", "-sDEVICE=pdfwrite",
            "-dCompatibilityLevel=1.5", "-dEmbedAllFonts=true",
            f"-sOutputFile={destination}", "-c", "<</NeverEmbed []>> setdistillerparams",
            "-f", str(source)]
    if shutil.which("gs"):
        subprocess.run(args, check=True)
        return
    # Some installations provide Ghostscript only as a shared library.
    path = ctypes.util.find_library("gs")
    if path is None:
        raise RuntimeError("Figure export requires Ghostscript (gs or libgs).")
    lib = ctypes.CDLL(path)
    instance = ctypes.c_void_p()
    if lib.gsapi_new_instance(ctypes.byref(instance), None) != 0:
        raise RuntimeError("Could not initialise Ghostscript.")
    try:
        argv = (ctypes.c_char_p * len(args))(*(os.fsencode(arg) for arg in args))
        result = lib.gsapi_init_with_args(instance, len(args), argv)
        exit_status = lib.gsapi_exit(instance)
        if result not in (0, -101) or exit_status != 0:
            raise RuntimeError(f"Ghostscript failed ({result}, {exit_status}).")
    finally:
        lib.gsapi_delete_instance(instance)


def save_figure(fig, name):
    folder = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory(dir=folder) as temporary:
        base = Path(temporary) / "base.pdf"
        fig.savefig(base, bbox_inches="tight", pad_inches=0.04)
        embed_fonts(base, folder / (name + ".pdf"))
    subprocess.run(["pdftocairo", "-png", "-singlefile", "-r", "200",
                    str(folder / (name + ".pdf")), str(folder / name)], check=True)
