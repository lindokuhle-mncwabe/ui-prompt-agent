# UI Prompt Agent

An intelligent agent that creates comprehensive UI generation prompts from high-level descriptions. Perfect for use with UI generation agents like Google's Stitch.

## Features

- **Intelligent Feature Expansion**: Automatically expands high-level concepts into detailed UI requirements
- **Framework Detection**: Automatically detects preferred UI frameworks (React, Vue, Angular, etc.)
- **Device Type Recognition**: Identifies target device types (mobile, desktop, responsive)
- **Comprehensive Knowledge Base**: Built-in UI patterns, best practices, and design guidelines
- **Multiple Target Agents**: Optimized prompts for different UI generation agents
- **Accessibility First**: Includes WCAG 2.1 AA compliance requirements
- **CLI Interface**: Easy-to-use command-line interface

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd ui-prompt-agent
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Quick Start

### Basic Usage

```bash
python main.py "Create a user management dashboard with tables and forms"
```

### With Specific Framework and Device

```bash
python main.py "Build an e-commerce product page" --framework vue --device mobile
```

### Interactive Mode

```bash
python main.py --interactive
```

## Usage Examples

### Example 1: User Management Dashboard

**Input:**
```
Create a user management dashboard with tables and forms
```

**Generated Features:**
- User registration and login forms
- Data tables with sorting and filtering
- User profile management
- Password reset functionality
- Account settings panels

### Example 2: E-commerce Application

**Input:**
```
Build an e-commerce product page with shopping cart
```

**Generated Features:**
- Product catalog grid
- Product detail views
- Shopping cart sidebar
- Checkout flow
- Payment forms

### Example 3: Mobile App Interface

**Input:**
```
Design a mobile login screen with social authentication
```

**Generated Features:**
- Touch-friendly form inputs
- Social login buttons
- Mobile-optimized layout
- Loading states
- Error handling

## Supported Frameworks

- **React** (default)
- **Vue**
- **Angular**
- **HTML/CSS**
- **Flutter**
- **SwiftUI**

## Supported Device Types

- **Desktop**
- **Mobile**
- **Tablet**
- **Responsive** (default)

## Target Agents

- **stitch_google** (default) - Optimized for Google's Stitch
- **general** - Generic UI generation prompts

## Architecture

The agent consists of several key components:

### 1. Feature Analyzer
- Analyzes user input for high-level concepts
- Maps concepts to specific UI features
- Detects frameworks and device types
- Generates user flows and requirements

### 2. Knowledge Base
- UI design patterns and best practices
- Component library recommendations
- Accessibility guidelines
- Responsive design principles

### 3. Prompt Template Engine
- Generates structured prompts from specifications
- Supports multiple target agents
- Customizable templates

### 4. Prompt Optimizer
- Optimizes prompts for specific UI generation agents
- Adds agent-specific requirements and best practices

## API Usage

### Python API

```python
from src.agent import UIPromptAgent, AgentFactory
from src.models import UIFramework, DeviceType

# Create agent
agent = AgentFactory.create_default_agent()

# Generate prompt
result = agent.create_prompt(
    "Create a user management dashboard",
    target_agent="stitch_google",
    framework=UIFramework.REACT,
    device_type=DeviceType.RESPONSIVE
)

# Access results
prompt = result["prompt"]
specification = result["specification"]
metadata = result["metadata"]

print(f"Generated prompt: {prompt}")
print(f"Components: {metadata['components_detected']}")
```

### Custom Agent Configuration

```python
custom_patterns = {
    "my_pattern": ["custom feature 1", "custom feature 2"]
}

custom_templates = {
    "my_template": "Custom template: {title} - {description}"
}

agent = AgentFactory.create_custom_agent(
    custom_patterns=custom_patterns,
    custom_templates=custom_templates
)
```

## CLI Options

```
usage: main.py [-h] [--framework {react,vue,angular,html_css,flutter,swiftui}]
               [--device {desktop,mobile,tablet,responsive}]
               [--agent {stitch_google,general}] [--analyze-only]
               [--interactive]
               [description ...]

Generate comprehensive UI prompts from high-level descriptions

positional arguments:
  description           High-level description of the UI you want to create

optional arguments:
  -h, --help            show this help message and exit
  --framework, -f       Target UI framework
  --device, -d          Target device type
  --agent, -a           Target UI generation agent
  --analyze-only        Only analyze the input without generating a prompt
  --interactive, -i     Run in interactive mode
```

## Testing

Run the test suite:

```bash
python tests/test_agent.py
```

## Project Structure

```
ui-prompt-agent/
├── src/
│   ├── __init__.py
│   ├── agent.py              # Main agent class
│   ├── models.py             # Data models and enums
│   ├── feature_analyzer.py   # Feature analysis logic
│   ├── prompt_engine.py      # Prompt generation
│   └── knowledge_base.py     # UI patterns and best practices
├── tests/
│   └── test_agent.py         # Unit tests
├── main.py                   # CLI interface
├── requirements.txt          # Python dependencies
└── README.md                # This file
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request

## License

This project is licensed under the MIT License.

## Examples

### Interactive Mode Session

```
UI Prompt Agent - Interactive Mode
Type 'quit' or 'exit' to end the session
Type 'help' for available commands
--------------------------------------------------

> Create a task management application

Analyzing: Create a task management application
==================================================

Generated Specification:
Title: Task Management Application
Framework: react
Device Type: responsive
Target Agent: stitch_google
Components: 12
User Flows: 4
Accessibility Requirements: 7

Components Required:
  - form (medium): create new item form
  - table (medium): list/table view with pagination
  - card (medium): search and filter controls
  - modal (medium): delete confirmation modal
  ...

Generated Prompt:
==================================================
You are an expert UI/UX designer and frontend developer...
```

### Advanced Usage

```python
# Analyze input without generating prompt
spec = agent.analyze_input_only("Create a banking dashboard")
print(f"Detected {len(spec.requirements)} components")
print(f"Framework: {spec.framework.value}")
print(f"Device: {spec.device_type.value}")

# Get knowledge base insights
insights = agent.get_knowledge_base_insights("form")
print(f"Available patterns: {len(insights['patterns'])}")
```

## Tips for Best Results

1. **Be Specific**: Include key features you want (e.g., "with search and filtering")
2. **Mention Framework**: If you have a preference, specify it (e.g., "React dashboard")
3. **Indicate Device**: Mention mobile, desktop, or responsive if important
4. **Use Domain Language**: Use terms like "dashboard", "management system", "e-commerce"
5. **Include Key Actions**: Mention important user actions (e.g., "user registration", "data export")

The agent will automatically expand your high-level description into comprehensive UI requirements with proper accessibility, responsive design, and best practices considerations.