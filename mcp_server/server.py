import sys
from pathlib import Path

# MUST BE AT THE VERY TOP: Add project root to sys.path before internal imports
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

try:
    from mcp.server.fastmcp import FastMCP
except ImportError:
    from fastmcp import FastMCP

from mcp_server.tools.file_ops import (
    render_component_template as _render_component_template,
    run_pytest as _run_pytest,
    write_api_component as _write_api_component,
)
from mcp_server.tools.openapi_parser import (
    parse_openapi_spec as _parse_openapi_spec,
)

mcp = FastMCP("API-Dev-Agent-Tools")


@mcp.tool()
def parse_openapi_spec(spec_path: str) -> dict:
    """Parses an OpenAPI YAML or JSON file and returns extracted endpoints, schemas, and fields."""
    return _parse_openapi_spec(spec_path)


@mcp.tool()
def render_component_template(template_name: str, context: dict) -> str:
    """Renders a Jinja2 template (e.g. 'controller.py.j2', 'service.py.j2', 'test_service.py.j2')."""
    return _render_component_template(template_name, context)


@mcp.tool()
def write_api_component(
    component_type: str, entity_name: str, code_content: str, base_dir: str = "app"
) -> str:
    """Writes component code into the Clean Architecture folder structure (model, schema, repository, service, controller, test)."""
    return _write_api_component(component_type, entity_name, code_content, base_dir)


@mcp.tool()
def run_pytest(test_target: str = "tests") -> dict:
    """Executes pytest against the specified test directory or file to verify generated code."""
    return _run_pytest(test_target)


if __name__ == "__main__":
    mcp.run()