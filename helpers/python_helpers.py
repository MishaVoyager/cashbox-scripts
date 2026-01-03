import os
import platform
from typing import Optional, List


def install_pip() -> None:
    if platform.system() == "Linux":
        os.system("sudo apt install python3-pip")
    else:
        os.system("python -m ensurepip")
        os.system("python3 -m ensurepip")


def install_libs(libs: Optional[List[str]]) -> None:
    if libs is not None:
        for lib in libs:
            os.system(f"python -m pip install {lib}")
            os.system(f"python3 -m pip install {lib}")


def install_requirements_from_file(requirements_path: str = "requirements.txt") -> None:
    os.system(f"python -m pip install -r {requirements_path}")
    os.system(f"python3 -m pip install -r {requirements_path}")
