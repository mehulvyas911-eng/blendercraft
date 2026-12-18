# Reference image matching

Analyze before modeling. Treat the reference as evidence, not a prompt to copy blindly. Record what is visible, uncertain, occluded, and outside frame.

## Analysis card
Identify: subject/category; framing and camera elevation/lens cues; silhouette and major proportions; primary/secondary shape groups; material/color blocks; key/fill/rim direction and shadow softness; background and ground; focal hierarchy; style/media cues; likely real-world scale. Mark uncertain dimensions as estimates. If multiple images conflict, ask which view/style is authoritative or assign each image a specific role.

## Match loop
1. Preserve the source image and attach/use it as a visual reference if the connected tool supports it.
2. Match camera/framing and blockout silhouette before materials. Capture a screenshot/render from the same approximate angle.
3. Compare in order: framing → silhouette/proportions → major negative spaces → material/value blocks → lighting → detail. Correct the highest-impact mismatch first.
4. Repeat after each major stage; never claim pixel-level image analysis unless a visual compare operation actually occurred.
5. Stop when the requested match criteria are met or when remaining differences are uncertain/source-ambiguous. Summarize the residual differences.

Do not overfit unseen surfaces. Use procedural or plausible construction for hidden regions and state that choice. Keep the reference unchanged; create copies/derivatives only as required by Blender tools.
