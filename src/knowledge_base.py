from typing import Dict, List, Any
import json


class UIKnowledgeBase:
    """Knowledge base containing UI patterns, best practices, and design guidelines"""
    
    def __init__(self):
        self.patterns = self._load_patterns()
        self.best_practices = self._load_best_practices()
        self.component_libraries = self._load_component_libraries()
        self.design_systems = self._load_design_systems()
    
    def _load_patterns(self) -> Dict[str, Any]:
        """Load UI design patterns"""
        return {
            "navigation": {
                "top_navigation": {
                    "description": "Horizontal navigation bar at the top of the page",
                    "components": ["nav", "ul", "li", "a"],
                    "features": ["logo placement", "menu items", "dropdown menus", "search bar", "user account"],
                    "best_practices": ["clear visual hierarchy", "responsive hamburger menu", "active state indicators"]
                },
                "sidebar_navigation": {
                    "description": "Vertical navigation sidebar",
                    "components": ["aside", "nav", "ul", "li"],
                    "features": ["collapsible sections", "nested navigation", "icons", "tooltips"],
                    "best_practices": ["consistent indentation", "clear section dividers", "expand/collapse animations"]
                },
                "breadcrumb_navigation": {
                    "description": "Hierarchical navigation trail",
                    "components": ["nav", "ol", "li"],
                    "features": ["clickable path segments", "separator symbols", "current page indicator"],
                    "best_practices": ["don't use on landing pages", "keep it simple", "show full hierarchy"]
                }
            },
            "forms": {
                "registration_form": {
                    "description": "User registration form with validation",
                    "components": ["form", "input", "label", "button", "div"],
                    "features": ["real-time validation", "password strength indicator", "terms checkbox", "email verification"],
                    "best_practices": ["clear error messages", "field highlighting", "progress indication", "minimal required fields"]
                },
                "search_form": {
                    "description": "Search interface with filters",
                    "components": ["form", "input", "select", "button"],
                    "features": ["autocomplete suggestions", "advanced filters", "search history", "result count"],
                    "best_practices": ["prominent search box", "clear filter options", "instant results", "search suggestions"]
                },
                "multi_step_form": {
                    "description": "Form broken into multiple steps",
                    "components": ["form", "fieldset", "button", "progress"],
                    "features": ["step indicator", "validation per step", "back/next navigation", "save progress"],
                    "best_practices": ["clear progress indication", "logical step grouping", "allow back navigation", "save draft functionality"]
                }
            },
            "data_display": {
                "data_table": {
                    "description": "Tabular data display with interactions",
                    "components": ["table", "thead", "tbody", "tr", "td"],
                    "features": ["sorting", "filtering", "pagination", "row selection", "inline editing"],
                    "best_practices": ["responsive design", "clear headers", "alternating row colors", "hover states"]
                },
                "card_grid": {
                    "description": "Grid layout of content cards",
                    "components": ["div", "article", "section"],
                    "features": ["responsive grid", "card actions", "image lazy loading", "quick view"],
                    "best_practices": ["consistent card sizes", "clear visual hierarchy", "meaningful hover effects", "loading skeletons"]
                },
                "kanban_board": {
                    "description": "Drag-and-drop task board",
                    "components": ["div", "section", "article"],
                    "features": ["drag and drop", "swimlanes", "card filtering", "quick add", "due dates"],
                    "best_practices": ["clear column headers", "smooth drag animations", "drop zone indicators", "overflow handling"]
                }
            },
            "feedback": {
                "toast_notifications": {
                    "description": "Temporary notification messages",
                    "components": ["div", "span", "button"],
                    "features": ["auto-dismiss", "manual close", "positioning", "types (success, error, warning)", "stacking"],
                    "best_practices": ["clear message hierarchy", "appropriate timing", "non-intrusive positioning", "actionable content"]
                },
                "modal_dialogs": {
                    "description": "Overlay dialogs for focused interactions",
                    "components": ["div", "dialog", "button"],
                    "features": ["overlay backdrop", "escape key close", "focus trapping", "size variants", "animation"],
                    "best_practices": ["clear purpose", "easy dismissal", "focus management", "accessible markup", "responsive sizing"]
                },
                "loading_states": {
                    "description": "Visual feedback during data loading",
                    "components": ["div", "span", "progress"],
                    "features": ["skeleton screens", "spinners", "progress bars", "shimmer effects", "loading text"],
                    "best_practices": ["match content structure", "smooth animations", "reasonable timeouts", "error state handling"]
                }
            }
        }
    
    def _load_best_practices(self) -> Dict[str, List[str]]:
        """Load UI/UX best practices"""
        return {
            "accessibility": [
                "Use semantic HTML elements",
                "Provide alt text for images",
                "Ensure keyboard navigation",
                "Maintain focus indicators",
                "Use ARIA labels appropriately",
                "Check color contrast ratios",
                "Provide text alternatives for non-text content"
            ],
            "responsive_design": [
                "Mobile-first approach",
                "Flexible grid layouts",
                "Responsive images",
                "Touch-friendly targets",
                "Viewport meta tag",
                "Breakpoint strategy",
                "Content prioritization"
            ],
            "performance": [
                "Optimize image sizes",
                "Minimize HTTP requests",
                "Use lazy loading",
                "Implement caching",
                "Minimize JavaScript",
                "Optimize CSS delivery",
                "Use CDNs for static assets"
            ],
            "usability": [
                "Clear visual hierarchy",
                "Consistent design patterns",
                "Intuitive navigation",
                "Feedback for user actions",
                "Error prevention and recovery",
                "Recognition over recall",
                "Flexibility and efficiency"
            ],
            "security": [
                "Input validation and sanitization",
                "HTTPS implementation",
                "Secure authentication",
                "CSRF protection",
                "Content Security Policy",
                "Secure cookie handling",
                "Prevent XSS attacks"
            ]
        }
    
    def _load_component_libraries(self) -> Dict[str, Any]:
        """Load component library information"""
        return {
            "react": {
                "component_libraries": [
                    {
                        "name": "Material-UI",
                        "description": "Google Material Design components",
                        "features": ["pre-built components", "theming", "responsive design"],
                        "best_for": ["enterprise applications", "material design projects"]
                    },
                    {
                        "name": "Ant Design",
                        "description": "Enterprise-class UI design language",
                        "features": ["comprehensive components", "design patterns", "internationalization"],
                        "best_for": ["enterprise applications", "admin dashboards"]
                    },
                    {
                        "name": "Chakra UI",
                        "description": "Simple, modular and accessible component library",
                        "features": ["accessibility first", "composable components", "dark mode"],
                        "best_for": ["rapid prototyping", "accessible applications"]
                    }
                ],
                "styling_solutions": [
                    {"name": "Styled Components", "type": "CSS-in-JS"},
                    {"name": "Emotion", "type": "CSS-in-JS"},
                    {"name": "CSS Modules", "type": "CSS"},
                    {"name": "Tailwind CSS", "type": "utility-first"}
                ]
            },
            "vue": {
                "component_libraries": [
                    {
                        "name": "Vuetify",
                        "description": "Material Design Component Framework for Vue",
                        "features": ["material design", "pre-built components", "a11y first"],
                        "best_for": ["material design projects", "enterprise applications"]
                    },
                    {
                        "name": "Element Plus",
                        "description": "A Vue 3 UI Library for Web",
                        "features": ["comprehensive components", "documentation", "internationalization"],
                        "best_for": ["admin systems", "desktop applications"]
                    }
                ],
                "styling_solutions": [
                    {"name": "Vue Scoped CSS", "type": "scoped"},
                    {"name": "CSS Modules", "type": "CSS"},
                    {"name": "Tailwind CSS", "type": "utility-first"}
                ]
            }
        }
    
    def _load_design_systems(self) -> Dict[str, Any]:
        """Load design system guidelines"""
        return {
            "color_systems": {
                "primary_colors": "Main brand colors for primary actions and branding",
                "secondary_colors": "Supporting colors for secondary elements",
                "neutral_colors": "Grayscale palette for text, backgrounds, and borders",
                "semantic_colors": "Colors for specific states (success, error, warning, info)",
                "best_practices": [
                    "Ensure sufficient contrast ratios",
                    "Use color consistently across components",
                    "Provide dark mode alternatives",
                    "Consider color blindness accessibility"
                ]
            },
            "typography": {
                "type_scale": "Consistent sizing hierarchy for text elements",
                "font_families": "Primary and secondary font choices",
                "line_height": "Vertical spacing for readability",
                "font_weights": "Weight variations for emphasis",
                "best_practices": [
                    "Maintain consistent type scale",
                    "Ensure readability across devices",
                    "Use appropriate contrast ratios",
                    "Limit font family variations"
                ]
            },
            "spacing": {
                "spacing_scale": "Consistent spacing increments (4px, 8px, 16px, etc.)",
                "layout_grids": "Grid systems for component alignment",
                "padding_margins": "Rules for internal and external spacing",
                "best_practices": [
                    "Use consistent spacing scale",
                    "Apply white space purposefully",
                    "Maintain visual rhythm",
                    "Consider responsive spacing"
                ]
            },
            "interaction": {
                "micro_interactions": "Small animations for user feedback",
                "transitions": "Smooth state changes",
                "hover_states": "Interactive element feedback",
                "loading_states": "Visual feedback during operations",
                "best_practices": [
                    "Keep animations subtle and purposeful",
                    "Maintain consistent timing functions",
                    "Provide clear feedback",
                    "Respect motion preferences"
                ]
            }
        }
    
    def get_pattern_recommendations(self, component_type: str) -> List[Dict[str, Any]]:
        """Get pattern recommendations for a component type"""
        recommendations = []
        
        for category, patterns in self.patterns.items():
            for pattern_name, pattern_info in patterns.items():
                if component_type.lower() in pattern_name.lower():
                    recommendations.append({
                        "name": pattern_name,
                        "category": category,
                        "description": pattern_info["description"],
                        "features": pattern_info["features"],
                        "best_practices": pattern_info["best_practices"]
                    })
        
        return recommendations
    
    def get_best_practices(self, category: str) -> List[str]:
        """Get best practices for a specific category"""
        return self.best_practices.get(category, [])
    
    def get_component_library_info(self, framework: str) -> Dict[str, Any]:
        """Get component library information for a framework"""
        return self.component_libraries.get(framework.lower(), {})
    
    def get_design_system_guidance(self, aspect: str) -> Dict[str, Any]:
        """Get design system guidance for specific aspects"""
        return self.design_systems.get(aspect, {})