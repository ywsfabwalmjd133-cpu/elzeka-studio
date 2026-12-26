import toolsManifest from "../../tools.json";

export interface ToolLayer {
  id: string;
  title_ar: string;
  title_en: string;
}

export interface StudioTool {
  id: string;
  order: number;
  name: string;
  layer: string;
  repo: string;
  local_windows_path: string;
  license: string;
  role_ar: string;
  templates_note: string;
}

// Single source of truth: loaded directly from root tools.json
export const TOOL_LAYERS: ToolLayer[] = toolsManifest.layers;
export const STUDIO_TOOLS: StudioTool[] = toolsManifest.tools;

export function getToolsByLayer(layerId: string): StudioTool[] {
  return STUDIO_TOOLS.filter((tool) => tool.layer === layerId).sort(
    (a, b) => a.order - b.order
  );
}
