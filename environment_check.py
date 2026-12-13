import importlib.util
import sys

print("=" * 50)
print("ENVIRONMENT CHECK")
print("=" * 50)

print("Python:", sys.version)
print("Executable:", sys.executable)
print("Platform:", sys.platform)

pacages = [
    "torch",
    "numpy",
    "pandas",
    "sklearn",
    "transformers",
    "torchvision",
    "torchaudio",
    "datasets",
]

print("\nInstalled packages:")
for package in pacages:
    instlled = importlib.util.find_spec(package) is not None
    print(f"{package}: {'INSTALLED' if instlled else 'NOT INSTALLED'}")

print("\n"+"=" * 50)
print("PYTORCH / GPU")
print("=" * 50)

try:
    import torch

    print("PyTorch version:", torch.__version__)
    print("CUDA available:", torch.cuda.is_available())

    if torch.cuda.is_available():
        print("GPU:", torch.cuda.get_device_name(0))
        props = torch.cuda.get_device_properties(0)

        print("VRAM:", round(props.total_memory/ (1024**3), 2), "Gb")
        print("CUDA version:", torch.version.cuda)

except ImportError as e:
    print("Pytorch is not installed")

except Exception as e:
    print("Error:", e)