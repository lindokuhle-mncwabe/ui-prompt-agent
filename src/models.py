from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum
import json


class UIComponent(Enum):
    BUTTON = "button"
    INPUT = "input"
    FORM = "form"
    NAVIGATION = "navigation"
    TABLE = "table"
    CARD = "card"
    MODAL = "modal"
    DROPDOWN = "dropdown"
    CHART = "chart"
    LAYOUT = "layout"


class UIFramework(Enum):
    REACT = "react"
    VUE = "vue"
    ANGULAR = "angular"
    HTML_CSS = "html_css"
    FLUTTER = "flutter"
    SWIFTUI = "swiftui"


class DeviceType(Enum):
    DESKTOP = "desktop"
    MOBILE = "mobile"
    TABLET = "tablet"
    RESPONSIVE = "responsive"


@dataclass
class UIRequirement:
    """Represents a UI requirement extracted from user input"""
    component: UIComponent
    description: str
    features: List[str]
    interactions: List[str]
    styling: Dict[str, Any]
    priority: str = "medium"


@dataclass
class UIPromptSpec:
    """Complete specification for UI generation prompt"""
    title: str
    description: str
    framework: UIFramework
    device_type: DeviceType
    requirements: List[UIRequirement]
    user_flows: List[str]
    design_considerations: List[str]
    technical_constraints: Dict[str, Any]
    accessibility_requirements: List[str]


class AgentConfig:
    """Configuration for the UI prompt agent"""
    
    def __init__(self):
        self.ui_patterns = self._load_ui_patterns()
        self.feature_mappings = self._load_feature_mappings()
        self.prompt_templates = self._load_prompt_templates()
    
    def _load_ui_patterns(self) -> Dict[str, Any]:
        """Load UI design patterns and best practices"""
        return {
            "form_patterns": [
                "validation feedback",
                "error states",
                "loading states", 
                "success confirmation",
                "progressive disclosure"
            ],
            "navigation_patterns": [
                "breadcrumb navigation",
                "search functionality",
                "filter controls",
                "pagination",
                "responsive menu"
            ],
            "data_display_patterns": [
                "sorting capabilities",
                "filtering options",
                "search functionality",
                "export features",
                "responsive tables"
            ]
        }
    
    def _load_feature_mappings(self) -> Dict[str, List[str]]:
        """Load mappings from high-level concepts to specific UI features"""
        return {
            "user_management": [
                "user registration form",
                "login/authentication interface", 
                "user profile display",
                "password reset flow",
                "account settings panel"
            ],
            "data_crud": [
                "create new item form",
                "edit existing item interface",
                "delete confirmation modal",
                "list/table view with pagination",
                "search and filter controls"
            ],
            "dashboard": [
                "key metrics cards",
                "data visualization charts",
                "recent activity feed",
                "quick action buttons",
                "date range selectors"
            ],
            "ecommerce": [
                "product catalog grid",
                "product detail view",
                "shopping cart sidebar",
                "checkout flow",
                "payment form"
            ]
        }
    
    def _load_prompt_templates(self) -> Dict[str, str]:
        """Load prompt templates for different UI generation agents"""
        return {
            "stitch_google": """
You are an expert UI/UX designer and frontend developer. Create a {framework} interface for:

{title}
{description}

REQUIREMENTS:
{requirements}

USER FLOWS:
{user_flows}

DESIGN CONSIDERATIONS:
{design_considerations}

TECHNICAL CONSTRAINTS:
{technical_constraints}

ACCESSIBILITY REQUIREMENTS:
{accessibility_requirements}

Please generate:
1. Complete component structure
2. Styling and layout specifications
3. Interaction patterns
4. State management approach
5. Responsive design considerations
""",
            "general_ui": """
Create a {framework} user interface with the following specifications:

Application: {title}
Description: {description}

Components needed:
{components}

Features to implement:
{features}

Design requirements:
{design_requirements}

Generate the complete UI implementation with proper styling, interactions, and responsive design.
"""
        }