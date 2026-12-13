# Rebuild

Requires Python with numpy, trimesh, manifold3d (see requirements.txt), plus Blender with numpy.

```sh
python build_model.py
python validate_model.py
blender -b -t 4 --python render_model.py -- --out "$PWD"
python check_framing.py
```

The generator creates the unified mesh, STL, face-colored 3MF, source component JSON and build summary. The renderer uses the actual unified mesh, saves scene.blend with hidden editable overlapping source components, then renders six views without source textures. Do not print the hidden overlapping construction collection as a finished mesh. Run the rebuild in a separate copy: it caches native PNGs, does not overwrite published WebP files or the original signed scene in the delivery directory, and may change ZIP metadata. For the current release, install Pillow and use `python verify_preview_webp.py` in the delivery directory to check its signed WebP views, or add the absolute path to the rebuilt previews directory to verify all decoded RGBA pixels against the generated files. Render hashes can differ between Blender versions/hardware; numerical geometry checks remain separately recorded. No measured scale or trial-print claim.
