# 图像转为png
import os
import re
from pathlib import Path
from typing import Any

try:
    import torch  # type: ignore
except Exception:  # pragma: no cover - optional dependency
    torch = None

from PIL import Image, PngImagePlugin

try:
    import folder_paths  # type: ignore
except Exception:  # pragma: no cover - optional dependency
    folder_paths = None


def _normalize_workflow_payload(payload: Any) -> dict[str, Any]:
    if isinstance(payload, dict):
        if "workflow" in payload:
            return payload
        return {"workflow": payload}
    if payload is None:
        return {"workflow": {}}
    return {"workflow": payload}


class ImageToPngNode:
    """将输入图像保存为 PNG，并输出原图像与工作流 JSON 数据。"""

    CATEGORY = "YTmmi/image"
    DESCRIPTION = '图像转为png：将图像保存为 PNG 文件，输出图像与工作流 JSON 信息'

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "图片": ("IMAGE",),
                "文件名前缀": ("STRING", {"default": "ComfyUI"}),
            },
            "optional": {
                "子文件夹": ("STRING", {"default": ""}),
            },
            "hidden": {
                "prompt": "PROMPT",
                "extra_pnginfo": "EXTRA_PNGINFO",
            },
        }

    RETURN_TYPES = ("IMAGE", "STRING")
    RETURN_NAMES = ("图片", "工作流json")
    FUNCTION = "save"
    OUTPUT_NODE = True
    OUTPUT_IS_LIST = (False, False)

    def save(self, **kwargs):
        image = kwargs.get("图片")
        filename_prefix = kwargs.get("文件名前缀", "ComfyUI")
        subfolder = kwargs.get("子文件夹", "")
        output_dir = kwargs.get("output_dir")
        json_mod = __import__("json")
        workflow_payload = self._collect_workflow_data(kwargs)
        workflow_json = json_mod.dumps(
            workflow_payload, ensure_ascii=False, sort_keys=True
        )
        output_dir_path = (
            Path(output_dir) if output_dir is not None else self._get_output_dir(subfolder)
        )
        output_dir_path.mkdir(parents=True, exist_ok=True)

        if image is None:
            return (None, workflow_json)

        pil_images = self._to_pil_images(image)
        safe_prefix = self._sanitize_filename(filename_prefix) or "ComfyUI"
        counter = self._next_counter(output_dir_path, safe_prefix)
        prompt = kwargs.get("prompt")
        extra_pnginfo = kwargs.get("extra_pnginfo")
        for pil_image in pil_images:
            filename = f"{safe_prefix}_{counter:05d}.png"
            output_path = output_dir_path / filename
            counter += 1
            pnginfo = PngImagePlugin.PngInfo()
            wrote_standard = False
            if prompt is not None:
                pnginfo.add_text("prompt", json_mod.dumps(prompt, ensure_ascii=False))
                wrote_standard = True
            if isinstance(extra_pnginfo, dict):
                for key, val in extra_pnginfo.items():
                    pnginfo.add_text(str(key), json_mod.dumps(val, ensure_ascii=False))
                    wrote_standard = True
            if not wrote_standard:
                pnginfo.add_text("workflow", workflow_json)
            pil_image.convert("RGB").save(output_path, format="PNG", pnginfo=pnginfo)

        return (image, workflow_json)

    def _next_counter(self, output_dir: Path, safe_prefix: str) -> int:
        pattern = re.compile(rf"^{re.escape(safe_prefix)}_(\d+)\.png$")
        max_num = 0
        if output_dir.exists():
            for entry in output_dir.iterdir():
                match = pattern.match(entry.name)
                if match:
                    max_num = max(max_num, int(match.group(1)))
        return max_num + 1

    def _collect_workflow_data(self, kwargs: dict[str, Any]) -> dict[str, Any]:
        extra_pnginfo = kwargs.get("extra_pnginfo")
        if isinstance(extra_pnginfo, dict) and extra_pnginfo:
            return _normalize_workflow_payload(extra_pnginfo)
        prompt = kwargs.get("prompt")
        if prompt:
            return _normalize_workflow_payload(prompt)
        return _normalize_workflow_payload({})

    def _sanitize_subfolder(self, base_dir: Path, subfolder: str) -> Path:
        raw = (subfolder or "").strip().replace("\\", "/")
        parts = [p for p in raw.split("/") if p and p not in (".", "..")]
        target = base_dir.joinpath(*parts) if parts else base_dir
        resolved_base = base_dir.resolve()
        resolved_target = target.resolve()
        try:
            resolved_target.relative_to(resolved_base)
        except ValueError:
            return resolved_base
        return resolved_target

    def _get_output_dir(self, subfolder: str) -> Path:
        base_dir = None
        if folder_paths is not None:
            try:
                base_dir = Path(folder_paths.get_output_directory())
            except Exception:
                base_dir = None
        if base_dir is None:
            base_dir = Path(os.getcwd()) / "output"
        return self._sanitize_subfolder(base_dir, subfolder)

    def _sanitize_filename(self, value: str) -> str:
        value = re.sub(r"[^A-Za-z0-9._-]+", "_", value.strip())
        return value or "ComfyUI"

    def _to_pil_images(self, image: Any) -> list[Image.Image]:
        if isinstance(image, Image.Image):
            return [image.convert("RGB")]

        if torch is not None and isinstance(image, torch.Tensor):
            if image.ndim == 4:
                tensors = [image[i] for i in range(image.shape[0])]
            else:
                tensors = [image]

            pil_images = []
            for tensor in tensors:
                if tensor.device.type != "cpu":
                    tensor = tensor.detach().cpu()
                array = tensor.numpy()
                if array.ndim == 4:
                    array = array[0]
                if array.ndim == 3:
                    if array.shape[-1] == 1:
                        array = array.repeat(3, axis=-1)
                    if array.shape[-1] == 4:
                        pil_image = Image.fromarray(
                            (array * 255).clip(0, 255).astype("uint8"), "RGBA"
                        )
                        pil_images.append(pil_image.convert("RGB"))
                        continue
                    pil_image = Image.fromarray(
                        (array * 255).clip(0, 255).astype("uint8"), "RGB"
                    )
                    pil_images.append(pil_image)
                else:
                    pil_images.append(
                        Image.fromarray((array * 255).clip(0, 255).astype("uint8"), "L")
                    )
            return pil_images

        if hasattr(image, "__iter__") and not isinstance(image, (str, bytes, dict)):
            result = []
            for item in image:
                result.extend(self._to_pil_images(item))
            return result

        raise TypeError(f"Unsupported image type: {type(image)!r}")


NODE_CLASS_MAPPINGS = {
    "ImageToPngNode": ImageToPngNode,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "ImageToPngNode": "图像转为png",
}

__all__ = [
    "ImageToPngNode",
    "NODE_CLASS_MAPPINGS",
    "NODE_DISPLAY_NAME_MAPPINGS",
]
