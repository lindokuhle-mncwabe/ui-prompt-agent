#!/usr/bin/env python3
"""
Example usage of the UI Prompt Agent
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from agent import UIPromptAgent, AgentFactory
from models import UIFramework, DeviceType


def example_basic_usage():
    """Example of basic agent usage"""
    print("=== Basic Usage Example ===")
    
    # Create agent
    agent = AgentFactory.create_default_agent()
    
    # Generate prompt
    user_input = "Create a user management dashboard with tables and forms"
    result = agent.create_prompt(user_input)
    
    print(f"Input: {user_input}")
    print(f"Detected Framework: {result['specification'].framework.value}")
    print(f"Device Type: {result['specification'].device_type.value}")
    print(f"Components Detected: {result['metadata']['components_detected']}")
    print(f"User Flows: {result['metadata']['user_flows']}")
    print()


def example_framework_specific():
    """Example with specific framework and device"""
    print("=== Framework-Specific Example ===")
    
    agent = AgentFactory.create_default_agent()
    
    user_input = "Build an e-commerce mobile app"
    result = agent.create_prompt(
        user_input,
        framework=UIFramework.VUE,
        device_type=DeviceType.MOBILE
    )
    
    print(f"Input: {user_input}")
    print(f"Framework: {result['specification'].framework.value}")
    print(f"Device Type: {result['specification'].device_type.value}")
    print("Components:")
    for req in result['specification'].requirements[:5]:  # Show first 5
        print(f"  - {req.component.value}: {req.description}")
    print()


def example_analysis_only():
    """Example of analysis without prompt generation"""
    print("=== Analysis Only Example ===")
    
    agent = AgentFactory.create_default_agent()
    
    user_input = "Create a banking dashboard with charts and transactions"
    spec = agent.analyze_input_only(user_input)
    
    print(f"Input: {user_input}")
    print(f"Title: {spec.title}")
    print(f"Framework: {spec.framework.value}")
    print(f"Device Type: {spec.device_type.value}")
    print("Requirements:")
    for req in spec.requirements[:5]:  # Show first 5
        print(f"  - {req.component.value} ({req.priority}): {req.description}")
    print()


def example_knowledge_base():
    """Example of knowledge base insights"""
    print("=== Knowledge Base Example ===")
    
    agent = AgentFactory.create_default_agent()
    
    # Get insights for form components
    insights = agent.get_knowledge_base_insights("form")
    
    print("Form Component Patterns:")
    for pattern in insights['patterns'][:3]:  # Show first 3
        print(f"  - {pattern['name']}: {pattern['description']}")
        print(f"    Features: {', '.join(pattern['features'][:3])}...")
    print()


def main():
    """Run all examples"""
    print("UI Prompt Agent - Usage Examples")
    print("=" * 50)
    print()
    
    try:
        example_basic_usage()
        example_framework_specific()
        example_analysis_only()
        example_knowledge_base()
        
        print("All examples completed successfully!")
        
    except Exception as e:
        print(f"Error running examples: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()