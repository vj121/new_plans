import os
import ezdxf
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
from ezdxf.addons.drawing.config import Configuration, BackgroundPolicy
import matplotlib.pyplot as plt

BASE_FOLDER = os.path.dirname(os.path.abspath(__file__))
OUTPUT_BASE = os.path.join(BASE_FOLDER, "previews")
os.makedirs(OUTPUT_BASE, exist_ok=True)

# White Background - Matrame - Correct
config = Configuration(
    background_policy=BackgroundPolicy.WHITE,
)

def convert_one(dxf_path, png_path):
    try:
        os.makedirs(os.path.dirname(png_path), exist_ok=True)
        doc = ezdxf.readfile(dxf_path)
        msp = doc.modelspace()
        fig = plt.figure(figsize=(8, 8), dpi=100)
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_facecolor("white")
        ctx = RenderContext(doc)
        backend = MatplotlibBackend(ax)
        Frontend(ctx, backend, config=config).draw_layout(msp, finalize=True)
        fig.savefig(png_path, dpi=100, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        print(f"Done: {png_path}")
        return True
    except Exception as e:
        print(f"Fail: {dxf_path} - {e}")
        return False

count = 0
success = 0
for root, dirs, files in os.walk(BASE_FOLDER):
    if "previews" in root:
        continue
    for file in files:
        if file.lower().endswith(".dxf"):
            count += 1
            dxf_path = os.path.join(root, file)
            rel_path = os.path.relpath(dxf_path, BASE_FOLDER)
            png_rel = rel_path[:-4] + ".png"
            png_path = os.path.join(OUTPUT_BASE, png_rel)
            if convert_one(dxf_path, png_path):
                success += 1

print(f"FINISHED! Total: {count}, Success: {success}")