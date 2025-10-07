import os
import subprocess
import sys
import importlib.metadata

requirements_file = "requirements.txt"

def is_installed(package: str, version: str | None = None, strict: bool = True) -> bool:
    try:
        installed_version = importlib.metadata.version(package)
        if version:
            return installed_version == version if strict else installed_version.startswith(version)
        return True
    except importlib.metadata.PackageNotFoundError:
        return False
    except Exception as e:
        print(f"[Warning] Failed to check package '{package}': {e}")
        return False
    
def run_pip(*args):
    subprocess.run([sys.executable, '-m', 'pip', 'install', '--no-warn-script-location', *args])

if os.path.exists(requirements_file):
    print(f"📦 Installing packages from '{requirements_file}'...")
    run_pip("-r", requirements_file)
    print("✅ Requirements installed successfully.")
else:
    print(f"⚠ '{requirements_file}' not found, skipping.")


if not is_installed("torch"):
    print("🔍 Installing PyTorch with CUDA support...")
    run_pip("torch", "torchaudio", "torchvision", "--index-url", "https://download.pytorch.org/whl/cu129")
else:
    import torch
    if not torch.cuda.is_available():
        print("⚠ PyTorch installed but CUDA not available. Installing CUDA-enabled version...")
        run_pip("torch", "torchaudio", "torchvision", "--index-url", "https://download.pytorch.org/whl/cu129")
    else:
        print("✅ PyTorch with CUDA is already installed.")

print("\n🎉 Setup complete!")
