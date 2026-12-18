# Production pipeline

## Modeling to retopo
Use a topology strategy suited to the asset: clean quad loops for deformation/subdivision; deliberate triangulated or mixed topology for rigid real-time props; high-poly sculpt plus retopo for bake workflows. Apply transforms only when needed and preserve construction modifiers until approved. Check normals, non-manifold edges, self-intersections and degenerate faces with available Blender tools; report any unavailable test.

## UVs and textures
Set target texture resolution and texel-density policy first. Mark logical seams, unwrap, inspect stretch/overlap, pack with padding for mipmaps and target bake dilation. Overlap/mirror UVs only when symmetry and bake/mask constraints permit. Use correct color management: color/albedo as sRGB, normal/roughness/metalness data as non-color. Pack or externalize assets per delivery requirement; verify texture paths.

## Materials and lighting
Use named, reusable materials. Separate base color, metalness, roughness, normal and emission roles; avoid implausible metallic albedo. Set scale-aware procedural mapping. Validate under neutral lighting and a final art-directed setup; use a simple gray material pass to distinguish geometry faults from shader noise.

## Real-time optimization
Establish a documented triangle/material/texture budget before detail. Reduce invisible/internal geometry; instance repeated parts; limit material slots and texture sets where useful. Build LODs only when requested and derive them from silhouette importance. Create collision proxies with clear naming and conservative shape; do not infer engine-specific naming without target/version context.

## Export gate
Confirm target engine/version, units, forward/up axes, object grouping, pivot/origin, applied transforms, triangulation policy, normals/tangents, animation/armature scope, and texture delivery. Save a native `.blend` when requested. Export only agreed formats (commonly FBX or glTF/GLB), with explicit settings; keep a clean export collection/selection. Re-import when possible and compare scale, shading, hierarchy and materials. Report exact output paths and verified checks.
