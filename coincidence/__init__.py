"""Exact tools for the ordinary–Hadamard product coincidence equation."""
from .core import kernels, diagonals, residual, recover, mixed, off, operator
from .branches import branch_info
from .recognition import recognize, gauge_equal

__all__ = ["kernels", "diagonals", "residual", "recover", "mixed", "off",
           "operator", "branch_info", "recognize", "gauge_equal"]
