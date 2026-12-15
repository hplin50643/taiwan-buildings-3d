# QA

- 14 geometry/format checks PASS in QA.json.
- Fresh-directory exact procedural rebuild PASS in REBUILD-QA.json.
- Blender mesh/material equality and source-image exclusion checked in BLEND-QA.json.
- Historical Cycles PNG bindings remain in RENDER-BINDING-QA.json. Current lossless previews are tied to the same six views, camera settings, mesh, and renderer by the decoded RGBA hashes in PREVIEW-PIXELS.json. See REBUILD.md for the original PNG archive and temporary re-render procedure.
- Framing evaluated in FRAMING-QA.json.

These checks validate digital artifacts, not historic dimensional accuracy, engineering stability or physical printability. See SOURCE-VISUAL-QA.json and SOURCES.md for source boundaries.
