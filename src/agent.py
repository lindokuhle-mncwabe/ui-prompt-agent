from typing import Dict, List, Optional, Any
from models import UIPromptSpec, UIFramework, DeviceType
from feature_analyzer import FeatureAnalyzer
from prompt_engine import PromptTemplateEngine, PromptOptimizer
from knowledge_base import UIKnowledgeBase
from models import AgentConfig


class UIPromptAgent:
    """Main agent for creating comprehensive UI generation prompts"""
    
    def __init__(self, config: Optional[AgentConfig] = None):
        self.config = config or AgentConfig()
        self.feature_analyzer = FeatureAnalyzer(self.config)
        self.prompt_engine = PromptTemplateEngine(self.config)
        self.prompt_optimizer = PromptOptimizer(self.config)
        self.knowledge_base = UIKnowledgeBase()
    
    def create_prompt(
        self, 
        user_input: str, 
        target_agent: str = "stitch_google",
        framework: Optional[UIFramework] = None,
        device_type: Optional[DeviceType] = None
    ) -> Dict[str, Any]:
        """
        Create a comprehensive UI generation prompt from user input
        
        Args:
            user_input: High-level description of desired UI
            target_agent: Target UI generation agent (stitch_google, general, etc.)
            framework: Preferred UI framework (auto-detected if not provided)
            device_type: Target device type (auto-detected if not provided)
        
        Returns:
            Dictionary containing the generated prompt and metadata
        """
        
        # Analyze user input and create specification
        spec = self.feature_analyzer.analyze_input(user_input)
        
        # Override framework and device type if provided
        if framework:
            spec.framework = framework
        if device_type:
            spec.device_type = device_type
        
        # Enhance specification with knowledge base insights
        spec = self._enhance_with_knowledge_base(spec)
        
        # Generate prompt using template engine
        prompt = self.prompt_engine.generate_prompt(spec, target_agent)
        
        # Optimize prompt for target agent
        optimized_prompt = self.prompt_optimizer.optimize_for_agent(prompt, target_agent)
        
        # Create result metadata
        result = {
            "prompt": optimized_prompt,
            "specification": spec,
            "target_agent": target_agent,
            "metadata": {
                "components_detected": len(spec.requirements),
                "framework": spec.framework.value,
                "device_type": spec.device_type.value,
                "user_flows": len(spec.user_flows),
                "accessibility_requirements": len(spec.accessibility_requirements)
            }
        }
        
        return result
    
    def _enhance_with_knowledge_base(self, spec: UIPromptSpec) -> UIPromptSpec:
        """Enhance specification with insights from knowledge base"""
        
        # Add pattern recommendations for each component
        for req in spec.requirements:
            component_type = req.component.value
            patterns = self.knowledge_base.get_pattern_recommendations(component_type)
            
            if patterns:
                # Add pattern-based features
                for pattern in patterns:
                    req.features.extend(pattern["features"])
                    # Remove duplicates while preserving order
                    req.features = list(dict.fromkeys(req.features))
        
        # Add relevant best practices
        all_best_practices = []
        
        # Add accessibility best practices
        all_best_practices.extend(self.knowledge_base.get_best_practices("accessibility"))
        
        # Add responsive design best practices if responsive
        if spec.device_type == DeviceType.RESPONSIVE:
            all_best_practices.extend(self.knowledge_base.get_best_practices("responsive_design"))
        
        # Add performance best practices
        all_best_practices.extend(self.knowledge_base.get_best_practices("performance"))
        
        # Add usability best practices
        all_best_practices.extend(self.knowledge_base.get_best_practices("usability"))
        
        # Merge with existing design considerations
        spec.design_considerations.extend(all_best_practices)
        spec.design_considerations = list(dict.fromkeys(spec.design_considerations))
        
        # Add component library recommendations
        library_info = self.knowledge_base.get_component_library_info(spec.framework.value)
        if library_info:
            library_recommendation = f"Consider using {spec.framework.value} component libraries: "
            libraries = [lib["name"] for lib in library_info.get("component_libraries", [])]
            if libraries:
                library_recommendation += ", ".join(libraries[:3])  # Limit to top 3
                spec.design_considerations.append(library_recommendation)
        
        return spec
    
    def get_supported_frameworks(self) -> List[str]:
        """Get list of supported UI frameworks"""
        return [framework.value for framework in UIFramework]
    
    def get_supported_agents(self) -> List[str]:
        """Get list of supported target agents"""
        return ["stitch_google", "general"]
    
    def get_supported_device_types(self) -> List[str]:
        """Get list of supported device types"""
        return [device.value for device in DeviceType]
    
    def analyze_input_only(self, user_input: str) -> UIPromptSpec:
        """Analyze user input without generating prompt (for debugging/inspection)"""
        return self.feature_analyzer.analyze_input(user_input)
    
    def get_knowledge_base_insights(self, component_type: str) -> Dict[str, Any]:
        """Get knowledge base insights for a specific component type"""
        patterns = self.knowledge_base.get_pattern_recommendations(component_type)
        
        insights = {
            "patterns": patterns,
            "best_practices": {
                "accessibility": self.knowledge_base.get_best_practices("accessibility"),
                "responsive_design": self.knowledge_base.get_best_practices("responsive_design"),
                "usability": self.knowledge_base.get_best_practices("usability")
            }
        }
        
        return insights


class AgentFactory:
    """Factory for creating configured UI prompt agents"""
    
    @staticmethod
    def create_default_agent() -> UIPromptAgent:
        """Create a default configured agent"""
        return UIPromptAgent()
    
    @staticmethod
    def create_custom_agent(
        custom_patterns: Optional[Dict[str, Any]] = None,
        custom_templates: Optional[Dict[str, str]] = None
    ) -> UIPromptAgent:
        """Create an agent with custom configuration"""
        
        # Create custom config
        config = AgentConfig()
        
        # Override with custom patterns if provided
        if custom_patterns:
            config.ui_patterns.update(custom_patterns)
        
        # Override with custom templates if provided
        if custom_templates:
            config.prompt_templates.update(custom_templates)
        
        return UIPromptAgent(config)