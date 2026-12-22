import ezdxf
import matplotlib.pyplot as plt
from pathlib import Path
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend

# Locate the generated CAD drawing
project_folder = Path(__file__).parent
drawing_path = project_folder / "datacentre_layout.dxf"

# Read the CAD drawing
doc = ezdxf.readfile(drawing_path)
msp = doc.modelspace()

# Create the preview window
fig, ax = plt.subplots(figsize=(14, 10))

# Configure the CAD renderer
context = RenderContext(doc)
backend = MatplotlibBackend(ax)

# Render the actual DXF geometry
Frontend(context, backend).draw_layout(
    msp, finalize=True
)

ax.set_aspect("equal")

# Add a project title
fig.suptitle(
    "DataCentre CAD Automation | Version 0.1",
    fontsize=16,
    fontweight="bold"
)

# Save a high-resolution preview
output_path = project_folder / "datacentre_preview.png"

fig.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

print("CAD preview successfully generated.")
print(f"Preview saved to: {output_path}")

# Display the drawing
plt.show()