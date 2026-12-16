import torch
import torchvision

print("=" * 50)
print("SYSTEM INFORMATION")
print("=" * 50)

print("PyTorch:", torch.__version__)
print("TorchVision:", torchvision.__version__)
print("CUDA available:", torch.cuda.is_available())
print("CUDA version:", torch.version.cuda)

if torch.cuda.is_available():
    props = torch.cuda.get_device_properties(0)

    print("GPU:", props.name)
    print(
        "GPU memory:",
        round(props.total_memory / 1024**3, 2),
        "GB"
    )

    x = torch.randn(1024, 1024, device="cuda")
    y = x @ x

    torch.cuda.synchronize()

    print("GPU computation: SUCCESS")
else:
    print("ERROR: CUDA is not available")

print("=" * 50)
