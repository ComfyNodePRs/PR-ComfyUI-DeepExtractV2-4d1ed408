<div align="center">

  <img src="https://github.com/abdozmantar/ComfyUI-DeepExtractV2/blob/main/assets/Logo.png?raw=true?raw=true" alt="logo" width="180px"/>

  [![Commit activity](https://img.shields.io/github/commit-activity/t/abdozmantar/ComfyUI-DeepExtractV2/main?cacheSeconds=0)](https://github.com/abdozmantar/ComfyUI-DeepExtractV2/commits/main)
  ![Last commit](https://img.shields.io/github/last-commit/abdozmantar/ComfyUI-DeepExtractV2/main?cacheSeconds=0)
  ![License](https://img.shields.io/github/license/abdozmantar/ComfyUI-DeepExtractV2)

# DeepExtractV2 Node for ComfyUI
</div>

### Transform any track in seconds: our DeepExtractV2 node isolates each audio element flawlessly, letting you remix, analyze, or enhance your music faster than ever, all from a single, ultra-efficient node.

<div align="center">

---
[**Installation**](#installation) | [**Usage**](#usage) | [**Troubleshooting**](#troubleshooting)  | [**Disclaimer**](#disclaimer)

---
</div>

## Installation

Follow these steps to add **ComfyUI-DeepExtractV2** to your ComfyUI setup and start separating audio tracks instantly:

### 1. Navigate to the ComfyUI `custom_nodes` Folder

Locate your ComfyUI installation folder. Inside, you will find a folder named `custom_nodes`.

> **Tip:** This is where all third-party nodes should be placed.

```text
ComfyUI/
└─ custom_nodes/
```

### 2. Clone the Repository

You can clone this repository directly into the `custom_nodes` folder. Open a terminal or command prompt and run:

```bash
cd path/to/ComfyUI/custom_nodes
git clone https://github.com/abdozmantar/ComfyUI-DeepExtractV2.git
```

This will download all necessary files into a folder named `ComfyUI-DeepExtractV2`.

### 3. (Optional) Update the Repository

If you already have the repository and want to update it with the latest version:

```bash
cd path/to/ComfyUI/custom_nodes/ComfyUI-DeepExtractV2
git pull origin main
```

### 4. Install Dependencies

Go to the node folder and install the requirements:

```bash
cd path/to/ComfyUI/custom_nodes/ComfyUI-DeepExtractV2
python install.py
```

> 💡 **Windows Users:** You can alternatively double-click `install.bat` to install all dependencies automatically.

This will ensure all necessary Python packages are installed in the environment ComfyUI uses.

### 5. Restart ComfyUI

After installing the node and its dependencies, restart ComfyUI.
The **DeepExtractV2 node** should now appear in the node list under your custom nodes.

### 6. Add the Node to Your Graph

Double-click anywhere in ComfyUI and **search for the node** by typing `DeepExtractV2`.
Alternatively, **right-click** anywhere, then navigate to:

```
Add Node > DeepExtractV2 > DeepExtractV2 - Separator
```

Click to add it to your graph and start separating audio tracks instantly.

<img src="https://github.com/abdozmantar/ComfyUI-DeepExtractV2/blob/main/assets/NodePath.png?raw=true" alt="webui-demo" width="100%"/>

## Node Preview

<img src="https://github.com/abdozmantar/ComfyUI-DeepExtractV2/blob/main/assets/NodeInterface.png?raw=true" alt="webui-demo" width="100%"/>