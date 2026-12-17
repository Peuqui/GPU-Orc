"""GPU-Orc: frees GPUs on request by asking the services that hold them to let go."""

from importlib.metadata import version

# The one source of the number is [project].version in pyproject.toml; the installed metadata carries it.
__version__ = version("gpu-orc")
