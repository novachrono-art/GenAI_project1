"""
Module : Transform
This file imports the transformation functions
from analyze.py so they can be used from here.
"""
from analyze import (
    transform_data,
    assign_grade,
    assign_result,
    compute_performance_score,
)

__all__ = [
    "transform_data",
    "assign_grade",
    "assign_result",
    "compute_performance_score"
]