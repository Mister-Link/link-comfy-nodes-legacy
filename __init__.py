"""Nodes split out of link-comfy-nodes because no current workflow uses them. See README.md."""

from pathlib import Path

from .nodes.color.apply_palette import ApplyPaletteNode
from .nodes.color.farthest import FarthestColorNode
from .nodes.image.batch import AddImageToBatchNode
from .nodes.image.crop_by_bbox import CropByBBoxNode
from .nodes.image.get_background_color import GetBackgroundColorNode
from .nodes.image.pixelate import ImagePixelateNode
from .nodes.image.resize import ResizeImageAndMaskBySideNode
from .nodes.image.rotate import ImageRotatorNode
from .nodes.pixel_art.node import ConvertToPixelArt
from .nodes.preview.alpha import PreviewImageAlpha
from .nodes.preview.fast_image import FastImagePreviewNode
from .nodes.preview.image_compare import ImageCompareNode
from .nodes.preview.spritesheet import SpritesheetPreviewNode
from .nodes.save.zip_folder import SaveFolderAsZip
from .nodes.text.concat import AdvancedStringConcat
from .nodes.text.markdown_preview import PreviewAsMarkdown
from .nodes.text.string_to_list import StringToListNode
from .nodes.video.average_mask_region_size import AverageMaskRegionSizeNode
from .nodes.wan.frame_adjuster import WANFramesToAddAndCut
from .nodes.wan.loop_frames import WANLoopFrames, WANUnloopFrames
from .nodes.wan.pose_strength import NativeWanPoseStrength
from .nodes.wan.shift_image_batch import ShiftImageBatchNode

NODE_CLASS_MAPPINGS = {
    "Average Mask Region Size": AverageMaskRegionSizeNode,
    "Add Image to Batch": AddImageToBatchNode,
    "Palettize": ApplyPaletteNode,
    "Farthest Color": FarthestColorNode,
    "Native Wan Pose Strength": NativeWanPoseStrength,
    "Pixelate": ImagePixelateNode,
    "Image Rotator": ImageRotatorNode,
    "Crop by BBox": CropByBBoxNode,
    "Get Background Color": GetBackgroundColorNode,
    "Resize Image and Mask by Side": ResizeImageAndMaskBySideNode,
    "Spritesheet Preview": SpritesheetPreviewNode,
    "PreviewImageAlpha": PreviewImageAlpha,
    "ConvertToPixelArt": ConvertToPixelArt,
    "Concat Strings": AdvancedStringConcat,
    "String to List": StringToListNode,
    "Save Folder as ZIP": SaveFolderAsZip,
    "PreviewAsMarkdown": PreviewAsMarkdown,
    "Fast Image Preview": FastImagePreviewNode,
    "Image Compare": ImageCompareNode,
    "Shift Image Batch": ShiftImageBatchNode,
    "WAN Frames to Add & Cut": WANFramesToAddAndCut,
    "WAN Loop Frames": WANLoopFrames,
    "WAN Unloop Frames": WANUnloopFrames,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "Average Mask Region Size": "Average Mask Region Size",
    "Add Image to Batch": "Add Image to Batch",
    "Palettize": "Apply Game Palette",
    "Farthest Color": "Find Furthest Color",
    "Native Wan Pose Strength": "Native Wan Pose Strength",
    "Pixelate": "Pixelate",
    "Image Rotator": "Rotate Image",
    "Crop by BBox": "Crop by BBox",
    "Get Background Color": "Get Background Color",
    "Resize Image and Mask by Side": "Resize Image and Mask by Side",
    "Spritesheet Preview": "Spritesheet Preview",
    "PreviewImageAlpha": "Preview Image (Alpha)",
    "ConvertToPixelArt": "Convert to Pixel Art",
    "Concat Strings": "Concat Strings",
    "String to List": "String to List",
    "Save Folder as ZIP": "Save Folder as ZIP",
    "PreviewAsMarkdown": "Preview as Markdown",
    "Fast Image Preview": "Fast Image Preview",
    "Image Compare": "Image Compare",
    "Shift Image Batch": "Shift Image Batch",
    "WAN Frames to Add & Cut": "WAN Frames to Add & Cut",
    "WAN Loop Frames": "WAN Loop Frames",
    "WAN Unloop Frames": "WAN Unloop Frames",
}

WEB_DIRECTORY = str(Path(__file__).parent / "web")

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
