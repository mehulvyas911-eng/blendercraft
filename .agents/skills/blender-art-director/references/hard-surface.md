# Hard-surface props and manufactured assets

## Brief and blockout
Lock scale and intended camera first. Decompose the reference into primary silhouette, functional forms, secondary panels, tertiary fasteners/decals. Block with primitives and establish silhouette/readability from hero distance before adding bevels. Identify moving parts, seams, material breaks and assembly logic; do not detail every surface equally.

## Modeling
Choose a non-destructive stack for iterative work: boolean cutters, bevels, weighted normals, mirror/array where appropriate. Keep booleans/manifold surfaces deliberate. Establish bevel width relative to object scale; vary only where real construction warrants it. Avoid razor edges, tiny unreadable greebles, coplanar overlays, and bevel stacks that destroy highlights. Use real thickness on hero silhouettes; use normal/material breakup only for detail below the target resolution.

## Polish and presentation
Use a coherent material family: substrate, coated metal, rubber/glass, emissive accents. Wear belongs on exposed edges, contact zones, cavities and touch points; do not distribute grunge uniformly. Confirm reflections describe the form. Render a neutral clay/silhouette check and a final three-quarter view. For game use follow `production-pipeline.md` for topology, UVs, budget, collision and export.
