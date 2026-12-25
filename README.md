# link-comfy-nodes-legacy

Nodes split out of [link-comfy-nodes](https://github.com/Mister-Link/link-comfy-nodes) on 2026-12-25
because no current workflow uses them. Nothing installs this pack by default. Split from commit `7e6730c`,
tagged `before-legacy-split` in link-comfy-nodes, which also has the full history of these files.

## If a workflow shows a missing node

Clone this next to link-comfy-nodes and restart ComfyUI. Node names are unchanged, so workflows reconnect
on their own, and the two packs can be installed together.

    git clone https://github.com/Mister-Link/link-comfy-nodes-legacy custom_nodes/link-comfy-nodes-legacy

To bring a node back for good, move its file and its `__init__.py` entries back to link-comfy-nodes.

## Nodes

| Node | File |
|---|---|
| Add Image to Batch | `nodes/image/batch.py` |
| Average Mask Region Size | `nodes/video/average_mask_region_size.py` |
| Concat Strings | `nodes/text/concat.py` |
| ConvertToPixelArt | `nodes/pixel_art/node.py` |
| Crop by BBox | `nodes/image/crop_by_bbox.py` |
| Farthest Color | `nodes/color/farthest.py` |
| Fast Image Preview | `nodes/preview/fast_image.py` |
| Get Background Color | `nodes/image/get_background_color.py` |
| Image Compare | `nodes/preview/image_compare.py` |
| Image Rotator | `nodes/image/rotate.py` |
| Native Wan Pose Strength | `nodes/wan/pose_strength.py` |
| Palettize | `nodes/color/apply_palette.py` |
| Pixelate | `nodes/image/pixelate.py` |
| PreviewAsMarkdown | `nodes/text/markdown_preview.py` |
| PreviewImageAlpha | `nodes/preview/alpha.py` |
| Resize Image and Mask by Side | `nodes/image/resize.py` |
| Save Folder as ZIP | `nodes/save/zip_folder.py` |
| Shift Image Batch | `nodes/wan/shift_image_batch.py` |
| Spritesheet Preview | `nodes/preview/spritesheet.py` |
| String to List | `nodes/text/string_to_list.py` |
| WAN Frames to Add & Cut | `nodes/wan/frame_adjuster.py` |
| WAN Loop Frames | `nodes/wan/loop_frames.py` |
| WAN Unloop Frames | `nodes/wan/loop_frames.py` |

Known issue: ConvertToPixelArt already failed before the split (`too many values to unpack`), since its engine
was changed for Pixel Art Studio. Pixel Art Studio replaces it.

## attic/

Files from link-comfy-nodes that no registered node used: old background-removal models, the frontend for the
removed VideoMaskEditor node, a patch for the old ComfyUI mask editor, unregistered nodes, `.bak` files and the Align Subject & Pose proof of concept.
Nothing here is loaded.
