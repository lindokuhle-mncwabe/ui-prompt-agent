from typing import Dict, List, Optional, Any
import re
from models import (
    UIRequirement, UIPromptSpec, UIComponent, UIFramework, 
    DeviceType, AgentConfig
)


class FeatureAnalyzer:
    """Analyzes user input and expands it into comprehensive UI features"""
    
    def __init__(self, config: AgentConfig):
        self.config = config
        self.feature_mappings = config.feature_mappings
        self.ui_patterns = config.ui_patterns
    
    def analyze_input(self, user_input: str) -> UIPromptSpec:
        """Analyze user input and create comprehensive UI specification"""
        
        # Extract basic information
        title = self._extract_title(user_input)
        description = self._extract_description(user_input)
        
        # Detect framework and device type
        framework = self._detect_framework(user_input)
        device_type = self._detect_device_type(user_input)
        
        # Extract and expand requirements
        requirements = self._extract_and_expand_requirements(user_input)
        
        # Generate user flows
        user_flows = self._generate_user_flows(requirements)
        
        # Add design considerations
        design_considerations = self._generate_design_considerations(requirements, device_type)
        
        # Add technical constraints
        technical_constraints = self._generate_technical_constraints(framework, device_type)
        
        # Add accessibility requirements
        accessibility_requirements = self._generate_accessibility_requirements()
        
        return UIPromptSpec(
            title=title,
            description=description,
            framework=framework,
            device_type=device_type,
            requirements=requirements,
            user_flows=user_flows,
            design_considerations=design_considerations,
            technical_constraints=technical_constraints,
            accessibility_requirements=accessibility_requirements
        )
    
    def _extract_title(self, user_input: str) -> str:
        """Extract or generate title from user input"""
        # Look for explicit title mentions
        title_patterns = [
            r"(?:title|name|call it)[^\w]*([^\n.,;!?]+)",
            r"create(?: a)? ([^\n.,;!?]+)",
            r"build(?: a)? ([^\n.,;!?]+)",
        ]
        
        for pattern in title_patterns:
            match = re.search(pattern, user_input, re.IGNORECASE)
            if match:
                return match.group(1).strip().title()
        
        # Generate title from first sentence
        first_sentence = user_input.split('.')[0].split('!')[0].split('?')[0]
        return first_sentence.strip().title()[:50] + "..."
    
    def _extract_description(self, user_input: str) -> str:
        """Extract detailed description from user input"""
        # Remove title-like phrases and get the core description
        lines = user_input.split('\n')
        description_lines = []
        
        for line in lines:
            line = line.strip()
            if line and not self._is_title_line(line):
                description_lines.append(line)
        
        return ' '.join(description_lines)[:500]
    
    def _is_title_line(self, line: str) -> bool:
        """Check if a line appears to be a title"""
        title_indicators = ['create', 'build', 'design', 'title:', 'name:']
        return any(indicator in line.lower() for indicator in title_indicators)
    
    def _detect_framework(self, user_input: str) -> UIFramework:
        """Detect preferred UI framework from user input"""
        framework_keywords = {
            UIFramework.REACT: ['react', 'jsx', 'tsx', 'next.js', 'nextjs'],
            UIFramework.VUE: ['vue', 'vuex', 'nuxt'],
            UIFramework.ANGULAR: ['angular', 'typescript', 'ts'],
            UIFramework.HTML_CSS: ['html', 'css', 'vanilla', 'plain'],
            UIFramework.FLUTTER: ['flutter', 'dart'],
            UIFramework.SWIFTUI: ['swiftui', 'swift', 'ios']
        }
        
        user_input_lower = user_input.lower()
        for framework, keywords in framework_keywords.items():
            if any(keyword in user_input_lower for keyword in keywords):
                return framework
        
        return UIFramework.REACT  # Default to React
    
    def _detect_device_type(self, user_input: str) -> DeviceType:
        """Detect target device type from user input"""
        device_keywords = {
            DeviceType.MOBILE: ['mobile', 'phone', 'android', 'ios', 'app'],
            DeviceType.DESKTOP: ['desktop', 'web', 'browser', 'pc'],
            DeviceType.TABLET: ['tablet', 'ipad'],
            DeviceType.RESPONSIVE: ['responsive', 'all devices', 'multi-device']
        }
        
        user_input_lower = user_input.lower()
        for device_type, keywords in device_keywords.items():
            if any(keyword in user_input_lower for keyword in keywords):
                return device_type
        
        return DeviceType.RESPONSIVE  # Default to responsive
    
    def _extract_and_expand_requirements(self, user_input: str) -> List[UIRequirement]:
        """Extract and expand UI requirements from user input"""
        requirements = []
        
        # Map high-level concepts to specific features
        for concept, features in self.feature_mappings.items():
            if self._concept_mentioned(user_input, concept):
                for feature in features:
                    component = self._identify_component_for_feature(feature)
                    requirements.append(UIRequirement(
                        component=component,
                        description=feature,
                        features=self._expand_feature_features(feature),
                        interactions=self._identify_interactions(feature),
                        styling=self._generate_styling_for_feature(feature),
                        priority=self._determine_priority(feature)
                    ))
        
        # Extract specific component mentions
        component_requirements = self._extract_component_requirements(user_input)
        requirements.extend(component_requirements)
        
        return requirements
    
    def _concept_mentioned(self, user_input: str, concept: str) -> bool:
        """Check if a high-level concept is mentioned in user input"""
        concept_keywords = {
            "user_management": ["user", "account", "login", "register", "profile"],
            "data_crud": ["create", "read", "update", "delete", "edit", "list", "table"],
            "dashboard": ["dashboard", "analytics", "metrics", "charts", "overview"],
            "ecommerce": ["shop", "store", "product", "cart", "checkout", "buy"]
        }
        
        keywords = concept_keywords.get(concept, [concept])
        user_input_lower = user_input.lower()
        
        return any(keyword in user_input_lower for keyword in keywords)
    
    def _identify_component_for_feature(self, feature: str) -> UIComponent:
        """Identify the primary UI component for a given feature"""
        component_mapping = {
            "form": UIComponent.FORM,
            "button": UIComponent.BUTTON,
            "input": UIComponent.INPUT,
            "navigation": UIComponent.NAVIGATION,
            "table": UIComponent.TABLE,
            "card": UIComponent.CARD,
            "modal": UIComponent.MODAL,
            "dropdown": UIComponent.DROPDOWN,
            "chart": UIComponent.CHART,
            "layout": UIComponent.LAYOUT
        }
        
        feature_lower = feature.lower()
        for keyword, component in component_mapping.items():
            if keyword in feature_lower:
                return component
        
        # Default based on feature content
        if "form" in feature_lower:
            return UIComponent.FORM
        elif "table" in feature_lower or "list" in feature_lower:
            return UIComponent.TABLE
        elif "chart" in feature_lower or "graph" in feature_lower:
            return UIComponent.CHART
        else:
            return UIComponent.CARD
    
    def _expand_feature_features(self, feature: str) -> List[str]:
        """Expand a feature into specific sub-features"""
        feature_lower = feature.lower()
        
        if "form" in feature_lower:
            return ["validation", "error handling", "submit button", "reset functionality"]
        elif "table" in feature_lower:
            return ["sorting", "filtering", "pagination", "search", "row selection"]
        elif "navigation" in feature_lower:
            return ["menu items", "active states", "dropdown support", "mobile hamburger"]
        elif "chart" in feature_lower:
            return ["data visualization", "legend", "tooltips", "responsive sizing"]
        else:
            return ["hover states", "click interactions", "loading states"]
    
    def _identify_interactions(self, feature: str) -> List[str]:
        """Identify user interactions for a feature"""
        feature_lower = feature.lower()
        
        interactions = []
        if "form" in feature_lower:
            interactions.extend(["form submission", "field validation", "error display"])
        if "table" in feature_lower:
            interactions.extend(["row click", "column sort", "filter apply"])
        if "button" in feature_lower:
            interactions.extend(["click action", "hover effect", "disabled state"])
        
        return interactions or ["click interaction", "hover feedback"]
    
    def _generate_styling_for_feature(self, feature: str) -> Dict[str, Any]:
        """Generate styling requirements for a feature"""
        feature_lower = feature.lower()
        
        base_styling = {
            "spacing": "consistent padding and margins",
            "typography": "readable font sizes and hierarchy",
            "colors": "coherent color scheme"
        }
        
        if "form" in feature_lower:
            base_styling.update({
                "layout": "vertical or horizontal form layout",
                "field_spacing": "consistent spacing between form fields",
                "button_styling": "prominent submit button styling"
            })
        elif "table" in feature_lower:
            base_styling.update({
                "row_spacing": "clear row separation",
                "header_styling": "distinct table header styling",
                "responsive_behavior": "horizontal scroll on small screens"
            })
        
        return base_styling
    
    def _determine_priority(self, feature: str) -> str:
        """Determine priority level for a feature"""
        high_priority_keywords = ["login", "authentication", "main", "primary", "core"]
        feature_lower = feature.lower()
        
        if any(keyword in feature_lower for keyword in high_priority_keywords):
            return "high"
        elif "secondary" in feature_lower or "optional" in feature_lower:
            return "low"
        else:
            return "medium"
    
    def _extract_component_requirements(self, user_input: str) -> List[UIRequirement]:
        """Extract explicitly mentioned component requirements"""
        requirements = []
        user_input_lower = user_input.lower()
        
        component_keywords = {
            UIComponent.BUTTON: ["button", "btn", "click"],
            UIComponent.INPUT: ["input", "field", "textbox", "textarea"],
            UIComponent.FORM: ["form", "submit", "validation"],
            UIComponent.NAVIGATION: ["nav", "menu", "header"],
            UIComponent.TABLE: ["table", "grid", "list"],
            UIComponent.CARD: ["card", "tile", "panel"],
            UIComponent.MODAL: ["modal", "popup", "dialog"],
            UIComponent.DROPDOWN: ["dropdown", "select", "picker"],
            UIComponent.CHART: ["chart", "graph", "visualization"]
        }
        
        for component, keywords in component_keywords.items():
            if any(keyword in user_input_lower for keyword in keywords):
                requirements.append(UIRequirement(
                    component=component,
                    description=f"Explicitly mentioned {component.value}",
                    features=self._expand_feature_features(component.value),
                    interactions=self._identify_interactions(component.value),
                    styling=self._generate_styling_for_feature(component.value),
                    priority="medium"
                ))
        
        return requirements
    
    def _generate_user_flows(self, requirements: List[UIRequirement]) -> List[str]:
        """Generate user flows based on requirements"""
        flows = []
        
        # Common flows based on requirement types
        components = [req.component for req in requirements]
        
        if UIComponent.FORM in components:
            flows.append("User fills out form and submits data")
            flows.append("User encounters validation errors and corrects them")
        
        if UIComponent.TABLE in components:
            flows.append("User views data table and applies filters")
            flows.append("User sorts table columns and navigates pages")
        
        if UIComponent.NAVIGATION in components:
            flows.append("User navigates between different sections")
            flows.append("User accesses main features from primary navigation")
        
        if UIComponent.MODAL in components:
            flows.append("User triggers modal and interacts with content")
            flows.append("User closes modal and returns to main interface")
        
        return flows or ["User interacts with the main interface"]
    
    def _generate_design_considerations(self, requirements: List[UIRequirement], device_type: DeviceType) -> List[str]:
        """Generate design considerations based on requirements and device type"""
        considerations = []
        
        # Device-specific considerations
        if device_type == DeviceType.MOBILE:
            considerations.extend([
                "Touch-friendly button sizes (minimum 44px)",
                "Thumb-friendly navigation placement",
                "Optimized for mobile viewport widths"
            ])
        elif device_type == DeviceType.DESKTOP:
            considerations.extend([
                "Keyboard navigation support",
                "Hover states for mouse interactions",
                "Optimized for desktop viewport widths"
            ])
        elif device_type == DeviceType.RESPONSIVE:
            considerations.extend([
                "Mobile-first responsive design",
                "Flexible layouts that adapt to screen sizes",
                "Touch and mouse interaction support"
            ])
        
        # Component-specific considerations
        for req in requirements:
            if req.component == UIComponent.FORM:
                considerations.append("Clear form validation and error messaging")
            elif req.component == UIComponent.TABLE:
                considerations.append("Accessible table structure with proper headers")
            elif req.component == UIComponent.NAVIGATION:
                considerations.append("Clear visual hierarchy and active states")
        
        return considerations or ["Follow modern UI/UX best practices"]
    
    def _generate_technical_constraints(self, framework: UIFramework, device_type: DeviceType) -> Dict[str, Any]:
        """Generate technical constraints based on framework and device type"""
        constraints = {
            "framework": framework.value,
            "device_target": device_type.value,
            "browser_support": "modern browsers" if device_type != DeviceType.MOBILE else "mobile browsers"
        }
        
        if framework == UIFramework.REACT:
            constraints.update({
                "component_architecture": "functional components with hooks",
                "state_management": "React hooks (useState, useEffect)",
                "styling_approach": "CSS modules or styled-components"
            })
        elif framework == UIFramework.VUE:
            constraints.update({
                "component_architecture": "Vue single-file components",
                "state_management": "Vue reactivity system",
                "styling_approach": "scoped CSS in SFC"
            })
        
        return constraints
    
    def _generate_accessibility_requirements(self) -> List[str]:
        """Generate standard accessibility requirements"""
        return [
            "WCAG 2.1 AA compliance",
            "Semantic HTML structure",
            "ARIA labels where needed",
            "Keyboard navigation support",
            "Color contrast compliance (4.5:1 minimum)",
            "Focus indicators for interactive elements",
            "Screen reader compatibility"
        ]