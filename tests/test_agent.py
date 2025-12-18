import unittest
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from agent import UIPromptAgent, AgentFactory
from models import UIFramework, DeviceType


class TestUIPromptAgent(unittest.TestCase):
    """Test cases for the UI Prompt Agent"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.agent = AgentFactory.create_default_agent()
    
    def test_basic_prompt_creation(self):
        """Test basic prompt creation functionality"""
        user_input = "Create a login form with validation"
        result = self.agent.create_prompt(user_input)
        
        # Check that result contains expected keys
        self.assertIn("prompt", result)
        self.assertIn("specification", result)
        self.assertIn("metadata", result)
        
        # Check that prompt is not empty
        self.assertTrue(result["prompt"].strip())
        
        # Check specification
        spec = result["specification"]
        self.assertTrue(spec.title.strip())
        self.assertIsNotNone(spec.framework)
        self.assertIsNotNone(spec.device_type)
        self.assertGreater(len(spec.requirements), 0)
    
    def test_framework_detection(self):
        """Test framework detection from user input"""
        # Test React detection
        result = self.agent.create_prompt("Create a React dashboard")
        self.assertEqual(result["specification"].framework, UIFramework.REACT)
        
        # Test Vue detection
        result = self.agent.create_prompt("Build a Vue application")
        self.assertEqual(result["specification"].framework, UIFramework.VUE)
        
        # Test Angular detection
        result = self.agent.create_prompt("Design an Angular interface")
        self.assertEqual(result["specification"].framework, UIFramework.ANGULAR)
    
    def test_device_type_detection(self):
        """Test device type detection from user input"""
        # Test mobile detection
        result = self.agent.create_prompt("Create a mobile app interface")
        self.assertEqual(result["specification"].device_type, DeviceType.MOBILE)
        
        # Test desktop detection
        result = self.agent.create_prompt("Build a desktop web application")
        self.assertEqual(result["specification"].device_type, DeviceType.DESKTOP)
        
        # Test responsive detection
        result = self.agent.create_prompt("Design a responsive website")
        self.assertEqual(result["specification"].device_type, DeviceType.RESPONSIVE)
    
    def test_feature_expansion(self):
        """Test that features are properly expanded"""
        user_input = "Create a user management system"
        result = self.agent.create_prompt(user_input)
        
        spec = result["specification"]
        
        # Should have user management related components
        component_types = [req.component.value for req in spec.requirements]
        self.assertIn("form", component_types)  # Registration/login forms
        
        # Should have expanded features
        all_features = []
        for req in spec.requirements:
            all_features.extend(req.features)
        
        # Check for expected user management features
        feature_text = " ".join(all_features).lower()
        self.assertIn("validation", feature_text)
        self.assertIn("form", feature_text)
    
    def test_accessibility_requirements(self):
        """Test that accessibility requirements are included"""
        user_input = "Create a simple website"
        result = self.agent.create_prompt(user_input)
        
        spec = result["specification"]
        
        # Should have accessibility requirements
        self.assertGreater(len(spec.accessibility_requirements), 0)
        
        # Check for specific accessibility requirements
        accessibility_text = " ".join(spec.accessibility_requirements).lower()
        self.assertIn("wcag", accessibility_text)
        self.assertIn("keyboard", accessibility_text)
        self.assertIn("aria", accessibility_text)
    
    def test_design_considerations(self):
        """Test that design considerations are included"""
        user_input = "Create a responsive application"
        result = self.agent.create_prompt(user_input)
        
        spec = result["specification"]
        
        # Should have design considerations
        self.assertGreater(len(spec.design_considerations), 0)
        
        # Check for responsive design considerations
        design_text = " ".join(spec.design_considerations).lower()
        self.assertIn("responsive", design_text)
        self.assertIn("mobile", design_text)
    
    def test_user_flows_generation(self):
        """Test that user flows are generated"""
        user_input = "Create a form with table"
        result = self.agent.create_prompt(user_input)
        
        spec = result["specification"]
        
        # Should have user flows
        self.assertGreater(len(spec.user_flows), 0)
        
        # Check for form-related user flows
        flow_text = " ".join(spec.user_flows).lower()
        self.assertIn("form", flow_text)
    
    def test_custom_framework_and_device(self):
        """Test overriding framework and device type"""
        user_input = "Create a simple interface"
        
        # Override framework and device
        result = self.agent.create_prompt(
            user_input, 
            framework=UIFramework.VUE,
            device_type=DeviceType.MOBILE
        )
        
        spec = result["specification"]
        self.assertEqual(spec.framework, UIFramework.VUE)
        self.assertEqual(spec.device_type, DeviceType.MOBILE)
    
    def test_different_target_agents(self):
        """Test different target agents"""
        user_input = "Create a dashboard"
        
        # Test stitch_google agent
        result_stitch = self.agent.create_prompt(user_input, target_agent="stitch_google")
        self.assertIn("STITCH-SPECIFIC", result_stitch["prompt"])
        
        # Test general agent
        result_general = self.agent.create_prompt(user_input, target_agent="general")
        self.assertNotIn("STITCH-SPECIFIC", result_general["prompt"])
    
    def test_empty_input_handling(self):
        """Test handling of empty or minimal input"""
        # Test with minimal input
        result = self.agent.create_prompt("form")
        self.assertTrue(result["prompt"].strip())
        
        # Should still generate some requirements
        spec = result["specification"]
        self.assertGreater(len(spec.requirements), 0)


class TestAgentFactory(unittest.TestCase):
    """Test cases for the Agent Factory"""
    
    def test_create_default_agent(self):
        """Test creating a default agent"""
        agent = AgentFactory.create_default_agent()
        self.assertIsInstance(agent, UIPromptAgent)
    
    def test_create_custom_agent(self):
        """Test creating a custom agent"""
        custom_patterns = {"test_pattern": ["test feature"]}
        custom_templates = {"test_template": "Test template: {title}"}
        
        agent = AgentFactory.create_custom_agent(
            custom_patterns=custom_patterns,
            custom_templates=custom_templates
        )
        
        self.assertIsInstance(agent, UIPromptAgent)


class TestFeatureAnalysis(unittest.TestCase):
    """Test cases for feature analysis"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.agent = AgentFactory.create_default_agent()
    
    def test_concept_mapping(self):
        """Test mapping of high-level concepts to features"""
        # Test user management concept
        spec = self.agent.analyze_input_only("Create a user management system")
        
        # Should have user management related requirements
        descriptions = [req.description.lower() for req in spec.requirements]
        user_mgmt_keywords = ["user", "login", "register", "profile"]
        
        found_user_mgmt = any(
            any(keyword in desc for keyword in user_mgmt_keywords)
            for desc in descriptions
        )
        self.assertTrue(found_user_mgmt, "Should detect user management features")
    
    def test_ecommerce_mapping(self):
        """Test e-commerce concept mapping"""
        spec = self.agent.analyze_input_only("Build an online store")
        
        # Should have e-commerce related requirements
        descriptions = [req.description.lower() for req in spec.requirements]
        ecommerce_keywords = ["product", "cart", "checkout", "shop"]
        
        found_ecommerce = any(
            any(keyword in desc for keyword in ecommerce_keywords)
            for desc in descriptions
        )
        self.assertTrue(found_ecommerce, "Should detect e-commerce features")
    
    def test_dashboard_mapping(self):
        """Test dashboard concept mapping"""
        spec = self.agent.analyze_input_only("Create an analytics dashboard")
        
        # Should have dashboard related requirements
        component_types = [req.component.value for req in spec.requirements]
        
        # Should include charts or cards for metrics
        self.assertTrue(
            "chart" in component_types or "card" in component_types,
            "Should include charts or cards for dashboard"
        )


if __name__ == "__main__":
    unittest.main()