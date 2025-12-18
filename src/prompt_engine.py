from typing import Dict, List, Optional, Any
import re
from models import (
    UIRequirement, UIPromptSpec, UIComponent, UIFramework, 
    DeviceType, AgentConfig
)


class PromptTemplateEngine:
    """Engine for generating prompts using templates and specifications"""
    
    def __init__(self, config: AgentConfig):
        self.config = config
        self.templates = config.prompt_templates
    
    def generate_prompt(
        self, 
        spec: UIPromptSpec, 
        template_name: str = "stitch_google"
    ) -> str:
        """Generate a complete prompt from specification"""
        
        template = self.templates.get(template_name, self.templates["general_ui"])
        
        # Format requirements
        requirements_text = self._format_requirements(spec.requirements)
        
        # Format user flows
        user_flows_text = "\n".join([f"- {flow}" for flow in spec.user_flows])
        
        # Format design considerations
        design_text = "\n".join([f"- {consideration}" for consideration in spec.design_considerations])
        
        # Format technical constraints
        constraints_text = "\n".join([f"- {k}: {v}" for k, v in spec.technical_constraints.items()])
        
        # Format accessibility requirements
        accessibility_text = "\n".join([f"- {req}" for req in spec.accessibility_requirements])
        
        # Generate components list
        components_text = self._format_components(spec.requirements)
        
        # Generate features list
        features_text = self._format_features(spec.requirements)
        
        return template.format(
            title=spec.title,
            description=spec.description,
            framework=spec.framework.value,
            device_type=spec.device_type.value,
            requirements=requirements_text,
            user_flows=user_flows_text,
            design_considerations=design_text,
            technical_constraints=constraints_text,
            accessibility_requirements=accessibility_text,
            components=components_text,
            features=features_text,
            design_requirements=design_text
        )
    
    def _format_requirements(self, requirements: List[UIRequirement]) -> str:
        """Format requirements as readable text"""
        formatted = []
        for req in requirements:
            req_text = f"**{req.component.value.title()}** (Priority: {req.priority})\n"
            req_text += f"Description: {req.description}\n"
            
            if req.features:
                req_text += f"Features: {', '.join(req.features)}\n"
            
            if req.interactions:
                req_text += f"Interactions: {', '.join(req.interactions)}\n"
            
            if req.styling:
                req_text += f"Styling: {req.styling}\n"
            
            formatted.append(req_text)
        
        return "\n\n".join(formatted)
    
    def _format_components(self, requirements: List[UIRequirement]) -> str:
        """Format components as a simple list"""
        components = [req.component.value for req in requirements]
        return "\n".join([f"- {comp}" for comp in components])
    
    def _format_features(self, requirements: List[UIRequirement]) -> str:
        """Format all features as a consolidated list"""
        all_features = []
        for req in requirements:
            all_features.extend(req.features)
            all_features.extend(req.interactions)
        
        # Remove duplicates while preserving order
        unique_features = list(dict.fromkeys(all_features))
        return "\n".join([f"- {feature}" for feature in unique_features])


class PromptOptimizer:
    """Optimizes prompts for specific UI generation agents"""
    
    def __init__(self, config: AgentConfig):
        self.config = config
    
    def optimize_for_agent(self, prompt: str, agent_type: str) -> str:
        """Optimize prompt for specific UI generation agent"""
        
        if agent_type == "stitch_google":
            return self._optimize_for_stitch(prompt)
        elif agent_type == "general":
            return self._optimize_for_general(prompt)
        else:
            return prompt
    
    def _optimize_for_stitch(self, prompt: str) -> str:
        """Add Stitch-specific optimizations"""
        stitch_additions = """
        
STITCH-SPECIFIC REQUIREMENTS:
- Use modern CSS with flexbox/grid layouts
- Implement proper component composition
- Include hover states and micro-interactions
- Ensure mobile-first responsive design
- Add loading states and skeleton screens
- Include proper error boundaries and fallbacks
"""
        return prompt + stitch_additions
    
    def _optimize_for_general(self, prompt: str) -> str:
        """Add general UI best practices"""
        general_additions = """
        
BEST PRACTICES:
- Follow accessibility guidelines (WCAG 2.1 AA)
- Implement proper semantic HTML
- Include keyboard navigation support
- Add ARIA labels where needed
- Ensure color contrast compliance
- Include focus indicators
"""
        return prompt + general_additions