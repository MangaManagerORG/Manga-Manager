import os
from os.path import abspath

from pathlib import Path

res_path = abspath(Path(__file__).resolve().parent.parent.parent / "res")


class ResourceLoader:
    """
        ResourceLoader loads resources from res/ folder for the application
    """

    @staticmethod
    def get(filename):
        return os.path.join(res_path, filename)
