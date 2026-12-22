import ezdxf
import matplotlib.pyplot as plt

from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend

# Load cable-routing drawing
doc = ezdxf.readfile("datacentre_cable_layout.dxf")
msp = doc.modelspace()

# Create preview
fig = plt.figure(figsize=(14, 10))
ax = fig.add_axes([0.05, 0.05, 0.9, 0.9])

context = RenderContext(doc)
backend = MatplotlibBackend(ax)

Frontend(context, backend).draw_layout(
    msp,
    finalize=True
)

ax.set_aspect("equal")
ax.set_title(
    "DataCentre CAD Automation | Cable Routing"
)

ax.set_xlabel("Distance (m)")
ax.set_ylabel("Distance (m)")

plt.savefig(
    "datacentre_cable_preview.png",
    dpi=200,
    bbox_inches="tight"
)

print("Cable-routing preview successfully generated.")
print("Saved: datacentre_cable_preview.png")

plt.show()