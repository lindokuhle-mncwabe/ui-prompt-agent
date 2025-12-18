#!/usr/bin/env python3
"""
CLI interface for the UI Prompt Agent
"""

import sys
import os
import argparse
from typing import Optional
from datetime import datetime

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    from src.agent import UIPromptAgent, AgentFactory
    from src.models import UIFramework, DeviceType
except ImportError as e:
    print(f"Import error: {e}")
    print("Please ensure all modules are properly created in the src directory")
    sys.exit(1)


def main():
    """Main CLI interface"""
    parser = argparse.ArgumentParser(
        description="Generate comprehensive UI prompts from high-level descriptions"
    )
    
    parser.add_argument(
        "description",
        nargs="*",
        help="High-level description of the UI you want to create"
    )
    
    parser.add_argument(
        "--framework", "-f",
        choices=["react", "vue", "angular", "html_css", "flutter", "swiftui"],
        help="Target UI framework"
    )
    
    parser.add_argument(
        "--device", "-d", 
        choices=["desktop", "mobile", "tablet", "responsive"],
        help="Target device type"
    )
    
    parser.add_argument(
        "--agent", "-a",
        choices=["stitch_google", "general"],
        default="stitch_google",
        help="Target UI generation agent"
    )
    
    parser.add_argument(
        "--analyze-only",
        action="store_true",
        help="Only analyze the input without generating a prompt"
    )
    
    parser.add_argument(
        "--interactive", "-i",
        action="store_true",
        help="Run in interactive mode"
    )
    
    args = parser.parse_args()
    
    # Create agent
    agent = AgentFactory.create_default_agent()
    
    if args.interactive:
        run_interactive_mode(agent)
        return
    
    # Get description from arguments or stdin
    if args.description:
        description = " ".join(args.description)
    else:
        print("Enter your UI description (press Ctrl+D when done):")
        try:
            description = sys.stdin.read().strip()
        except KeyboardInterrupt:
            print("\nOperation cancelled.")
            return
    
    if not description:
        print("Error: No description provided.")
        parser.print_help()
        return
    
    # Convert framework and device if provided
    framework = UIFramework(args.framework) if args.framework else None
    device_type = DeviceType(args.device) if args.device else None
    
    print(f"\nAnalyzing: {description}")
    print("=" * 50)
    
    if args.analyze_only:
        # Just analyze the input
        spec = agent.analyze_input_only(description)
        print_analysis(spec)
    else:
        # Generate full prompt
        result = agent.create_prompt(
            description, 
            args.agent, 
            framework, 
            device_type
        )
        
        print_result(result)


def run_interactive_mode(agent: UIPromptAgent):
    """Run the agent in interactive mode"""
    print("UI Prompt Agent - Interactive Mode")
    print("Type 'quit' or 'exit' to end the session")
    print("Type 'help' for available commands")
    print("-" * 50)
    
    while True:
        try:
            user_input = input("\n> ").strip()
            
            if user_input.lower() in ['quit', 'exit']:
                print("Goodbye!")
                break
            elif user_input.lower() == 'help':
                print_help()
            elif user_input.lower() == 'frameworks':
                print("Supported frameworks:", ", ".join(agent.get_supported_frameworks()))
            elif user_input.lower() == 'agents':
                print("Supported agents:", ", ".join(agent.get_supported_agents()))
            elif user_input.lower() == 'devices':
                print("Supported device types:", ", ".join(agent.get_supported_device_types()))
            elif not user_input:
                continue
            else:
                print(f"\nAnalyzing: {user_input}")
                print("=" * 50)
                
                result = agent.create_prompt(user_input)
                print_result(result)
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")


def print_help():
    """Print help information"""
    commands = """
Available commands:
  help           - Show this help message
  frameworks     - List supported frameworks
  agents         - List supported target agents
  devices        - List supported device types
  quit/exit      - Exit the interactive mode

Usage examples:
  Create a user management dashboard with tables and forms
  Build an e-commerce product page with shopping cart
  Design a mobile login screen with social auth
"""
    print(commands)


def print_analysis(spec):
    """Print analysis results"""
    print(f"\nAnalysis Results:")
    print(f"Title: {spec.title}")
    print(f"Framework: {spec.framework.value}")
    print(f"Device Type: {spec.device_type.value}")
    print(f"Components: {len(spec.requirements)}")
    
    print(f"\nComponents:")
    for req in spec.requirements:
        print(f"  - {req.component.value}: {req.description}")
        if req.features:
            print(f"    Features: {', '.join(req.features[:3])}...")
    
    print(f"\nUser Flows ({len(spec.user_flows)}):")
    for flow in spec.user_flows[:3]:
        print(f"  - {flow}")
    
    print(f"\nDesign Considerations ({len(spec.design_considerations)}):")
    for consideration in spec.design_considerations[:3]:
        print(f"  - {consideration}")


def save_prompt_to_file(spec, prompt: str) -> str:
    """
    Save the generated prompt to a markdown file.
    
    Args:
        spec: The UI specification containing the title
        prompt: The generated prompt text
    
    Returns:
        The filename where the prompt was saved
    """
    # Create filename from date and app name
    date_str = datetime.now().strftime("%Y-%m-%d")
    app_name = spec.title.lower().replace(" ", "-")
    filename = f"{date_str}-{app_name}.md"
    
    # Prepare markdown content
    markdown_content = f"""# {spec.title}

**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## Prompt

{prompt}
"""
    
    # Write to file
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        return filename
    except Exception as e:
        print(f"Warning: Could not save prompt to file: {e}")
        return None


def print_result(result):
    """Print the complete result"""
    spec = result["specification"]
    metadata = result["metadata"]
    
    print(f"\nGenerated Specification:")
    print(f"Title: {spec.title}")
    print(f"Framework: {spec.framework.value}")
    print(f"Device Type: {spec.device_type.value}")
    print(f"Target Agent: {result['target_agent']}")
    print(f"Components: {metadata['components_detected']}")
    print(f"User Flows: {metadata['user_flows']}")
    print(f"Accessibility Requirements: {metadata['accessibility_requirements']}")
    
    print(f"\nComponents Required:")
    for req in spec.requirements:
        print(f"  - {req.component.value} ({req.priority}): {req.description}")
    
    print(f"\nUser Flows:")
    for flow in spec.user_flows:
        print(f"  - {flow}")
    
    print(f"\nDesign Considerations:")
    for consideration in spec.design_considerations:
        print(f"  - {consideration}")
    
    print(f"\nAccessibility Requirements:")
    for req in spec.accessibility_requirements:
        print(f"  - {req}")
    
    print(f"\nGenerated Prompt:")
    print("=" * 50)
    print(result["prompt"])
    print("=" * 50)
    
    # Save prompt to markdown file
    filename = save_prompt_to_file(spec, result["prompt"])
    if filename:
        print(f"\n✓ Prompt saved to: {filename}")


if __name__ == "__main__":
    main()