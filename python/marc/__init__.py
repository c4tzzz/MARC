"""Reference implementation for draft-c4tz-marc-03."""

from .disclosure import project_disclosure
from .evaluation import EvaluationResult, evaluate_observations
from .models import CoreRecord, DisclosureRecord, Uncertainty
from .validator import ValidationResult, validate_core, validate_disclosure

__all__ = [
    "CoreRecord",
    "DisclosureRecord",
    "EvaluationResult",
    "Uncertainty",
    "ValidationResult",
    "evaluate_observations",
    "project_disclosure",
    "validate_core",
    "validate_disclosure",
]

__version__ = "0.3.0"
