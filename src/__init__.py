"""
UI Prompt Agent - An intelligent agent for creating comprehensive UI generation prompts.

This package provides tools for analyzing high-level UI requirements and generating
detailed prompts for UI generation agents like Google's Stitch.
"""

from .agent import UIPromptAgent, AgentFactory
from .models import (
    UIComponent, UIFramework, DeviceType, UIRequirement, 
    UIPromptSpec, AgentConfig
)
from .feature_analyzer import FeatureAnalyzer
from .prompt_engine import PromptTemplateEngine, PromptOptimizer
from .knowledge_base import UIKnowledgeBase

__version__ = "1.0.0"
__author__ = "UI Prompt Agent Team"

__all__ = [
    "UIPromptAgent",
    "AgentFactory", 
    "UIComponent",
    "UIFramework", 
    "DeviceType",
    "UIRequirement",
    "UIPromptSpec",
    "AgentConfig",
    "FeatureAnalyzer",
    "PromptTemplateEngine", 
    "PromptOptimizer",
    "UIKnowledgeBase"
]