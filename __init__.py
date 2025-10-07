
import sys
import os

repo_dir = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, repo_dir)
original_modules = sys.modules.copy()

# Place aside existing modules if using a1111 web ui
modules_used = [
    "demucs",
    "demucs.demucs",
    "demucs.hdemucs",
    "demucs.htdemucs",
    "utils",
]
original_webui_modules = {}
for module in modules_used:
    if module in sys.modules:
        original_webui_modules[module] = sys.modules.pop(module)

from .node import DeepExtractV2Node

NODE_CLASS_MAPPINGS = {
    "DeepExtractV2Node": DeepExtractV2Node
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "DeepExtractV2Node": "🎵 Deep Extract - Vocal Separator"
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]