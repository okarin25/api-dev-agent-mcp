import subprocess
import sys
from pathlib import Path
from typing import Any, Dict
from jinja2 import Environment, FileSystemLoader

TEMPLATE_DIR = Path(__file__).parent.parent / "templates"
jinja_env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))


def render_component_template(template_name: str, context: Dict[str, Any]) -> str:
    """
    Renders a pre-defined Jinja2 code template with context arguments.
    """
    try:
        template = jinja_env.get_template(template_name)
        return template.render(**context)
    except Exception as e:
        return f"Template Rendering Error: {str(e)}"


def write_api_component(
    component_type: str,
    entity_name: str,
    code_content: str,
    base_dir: str = "app"
) -> str:
    """
    Writes generated code to the standardized Clean Architecture directory layout.
    """
    entity_slug = entity_name.lower()
    mapping = {
        "model": f"{base_dir}/models/{entity_slug}.py",
        "schema": f"{base_dir}/schemas/{entity_slug}.py",
        "repository": f"{base_dir}/repositories/{entity_slug}_repository.py",
        "service": f"{base_dir}/services/{entity_slug}_service.py",
        "controller": f"{base_dir}/controllers/{entity_slug}_controller.py",
        "test": f"tests/test_{entity_slug}_service.py",
    }

    if component_type not in mapping:
        return f"Error: Invalid component_type '{component_type}'. Allowed: {list(mapping.keys())}"

    target_path = Path(mapping[component_type])
    target_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(code_content)
        return f"Successfully created {component_type} at: {target_path}"
    except Exception as e:
        return f"Failed to write file {target_path}: {str(e)}"


def run_pytest(test_target: str = "tests") -> Dict[str, Any]:
    """
    Executes pytest on target path using the active virtual environment Python binary.
    """
    python_executable = sys.executable
    try:
        result = subprocess.run(
            [python_executable, "-m", "pytest", test_target, "-v", "--tb=short"],
            capture_output=True,
            text=True,
            timeout=30,
        )
        return {
            "success": result.returncode == 0,
            "exit_code": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
        }
    except subprocess.TimeoutExpired:
        return {"success": False, "exit_code": -1, "error": "Pytest execution timed out after 30s."}
    except Exception as e:
        return {"success": False, "exit_code": -1, "error": str(e)}