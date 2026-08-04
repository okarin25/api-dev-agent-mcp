import json
from pathlib import Path
from typing import Any, Dict
import yaml


def parse_openapi_spec(spec_path: str) -> Dict[str, Any]:
    """
    Parses an OpenAPI YAML or JSON file and returns extracted endpoints,
    schemas, and HTTP operations ready for code generation.
    """
    file_path = Path(spec_path)
    if not file_path.exists():
        return {"error": f"File not found: {spec_path}"}

    try:
        content = file_path.read_text(encoding="utf-8")
        if file_path.suffix.lower() in [".yaml", ".yml"]:
            spec_data = yaml.safe_load(content)
        elif file_path.suffix.lower() == ".json":
            spec_data = json.loads(content)
        else:
            return {"error": f"Unsupported file extension: {file_path.suffix}"}
    except Exception as e:
        return {"error": f"Failed to parse spec file: {str(e)}"}

    title = spec_data.get("info", {}).get("title", "API Service")
    version = spec_data.get("info", {}).get("version", "1.0.0")
    paths = spec_data.get("paths", {})
    schemas = spec_data.get("components", {}).get("schemas", {})

    endpoints = []
    for path, methods in paths.items():
        for method, details in methods.items():
            if method.lower() in ["get", "post", "put", "patch", "delete"]:
                endpoints.append({
                    "path": path,
                    "method": method.upper(),
                    "summary": details.get("summary", ""),
                    "operation_id": details.get("operationId", ""),
                    "tags": details.get("tags", []),
                })

    parsed_schemas = {}
    for schema_name, schema_def in schemas.items():
        properties = schema_def.get("properties", {})
        required = schema_def.get("required", [])
        parsed_schemas[schema_name] = {
            "type": schema_def.get("type", "object"),
            "required": required,
            "fields": [
                {
                    "name": prop_name,
                    "type": prop_info.get("type", "string"),
                    "format": prop_info.get("format"),
                    "is_required": prop_name in required,
                }
                for prop_name, prop_info in properties.items()
            ],
        }

    return {
        "title": title,
        "version": version,
        "endpoint_count": len(endpoints),
        "schema_count": len(parsed_schemas),
        "endpoints": endpoints,
        "schemas": parsed_schemas,
    }