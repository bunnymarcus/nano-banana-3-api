"""Nano Banana API client for Runblob — Nano Banana 3, Nano Banana Pro, Nano Banana 2.

One file, one dependency (`requests`). Copy it into your project or install from this repo.

    from nano_banana import NanoBanana

    nb = NanoBanana()                                  # reads RUNBLOB_API_KEY
    image = nb.generate("A glass greenhouse on moss, morning light", model="pro", quality="2k")
    print(image["result_image_url"])

Get an API key: https://runblob.io/?utm_source=github&utm_medium=code&utm_campaign=nano-banana-3-api&utm_content=docstring&utm_term=nano-banana-3-api&rb_cl=gh-nb3-api
"""

from __future__ import annotations

import os
import time
import uuid
from typing import Any, Iterable

import requests

BASE_URL = "https://platform.runblob.io/v1/gemini"

# Models live on Runblob today. "nano-banana-3" is added the day it goes live on Runblob (see README).
MODELS = ("pro", "v2_1", "v2", "v2_lite", "standard")
QUALITIES = ("standard", "2k", "4k")
ASPECT_RATIOS = ("auto", "21:9", "16:9", "4:3", "3:2", "1:1", "9:16", "3:4", "2:3", "5:4", "4:5")
TERMINAL = ("completed", "failed")


class NanoBananaError(Exception):
    """A request was rejected, or a generation finished with status `failed`."""

    def __init__(self, message: str, status_code: int | None = None, code: str | None = None):
        super().__init__(message)
        self.status_code, self.code = status_code, code


class NanoBanana:
    def __init__(self, api_key: str | None = None, base_url: str = BASE_URL, timeout: float = 30.0):
        self.api_key = api_key or os.environ.get("RUNBLOB_API_KEY")
        if not self.api_key:
            raise NanoBananaError("Set RUNBLOB_API_KEY or pass api_key=... (get one at https://runblob.io/?utm_source=github&utm_medium=code&utm_campaign=nano-banana-3-api&utm_content=missing-key-error&utm_term=nano-banana-3-api&rb_cl=gh-nb3-api)")
        self.base_url, self.timeout = base_url.rstrip("/"), timeout
        self.session = requests.Session()
        self.session.headers.update({"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"})

    # ── low level ─────────────────────────────────────────────────────────────────────────────

    def _request(self, method: str, path: str, **kwargs: Any) -> Any:
        response = self.session.request(method, self.base_url + path, timeout=self.timeout, **kwargs)
        if response.status_code >= 400:
            try:
                detail = response.json().get("detail")
            except ValueError:
                detail = response.text[:300]
            raise NanoBananaError(f"HTTP {response.status_code}: {detail}", response.status_code,
                                  detail if isinstance(detail, str) else None)
        return response.json()

    def submit(self, prompt: str, *, model: str = "pro", quality: str = "standard", aspect_ratio: str = "auto",
               images: Iterable[str] | None = None, temperature: float | None = None,
               callback_url: str | None = None, idempotency_key: str | None = None) -> dict[str, Any]:
        """Create a task. Returns {"task_uuid", "status": "pending", "price"} without waiting.

        images: reference/edit images as https URLs or base64 strings (up to 10 for pro / v2 models, 20 MB each).
        idempotency_key: retrying with the same key never creates (or charges) a second task.
        """
        body: dict[str, Any] = {"prompt": prompt, "model": model, "quality": quality, "aspect_ratio": aspect_ratio}
        if images:
            body["images"] = list(images)
        if temperature is not None:
            body["temperature"] = temperature
        if callback_url:
            body["callback_url"] = callback_url
        headers = {"Idempotency-Key": idempotency_key or str(uuid.uuid4())}
        return self._request("POST", "/generate", json=body, headers=headers)

    def status(self, task_uuid: str) -> dict[str, Any]:
        """{"task_uuid", "status", "prompt", "result_image_url", "message"}"""
        return self._request("GET", f"/generations/{task_uuid}")

    def history(self, limit: int = 50, offset: int = 0) -> list[dict[str, Any]]:
        return self._request("GET", "/generations", params={"limit": limit, "offset": offset})

    def wait(self, task_uuid: str, *, timeout: float = 360, poll_every: float = 5) -> dict[str, Any]:
        """Poll until the task is completed or failed. Images usually take 20-90 seconds."""
        deadline = time.monotonic() + timeout
        while True:
            task = self.status(task_uuid)
            if task["status"] == "completed":
                return task
            if task["status"] == "failed":
                raise NanoBananaError(f"Generation failed: {task.get('message')}", code=task.get("message"))
            if time.monotonic() >= deadline:
                raise NanoBananaError(f"Still {task['status']} after {timeout:.0f}s; check later with status()")
            time.sleep(poll_every)

    # ── high level ────────────────────────────────────────────────────────────────────────────

    def generate(self, prompt: str, **options: Any) -> dict[str, Any]:
        """Text-to-image: submit and wait. Returns the completed task with `result_image_url`."""
        wait_options = {k: options.pop(k) for k in ("timeout", "poll_every") if k in options}
        return self.wait(self.submit(prompt, **options)["task_uuid"], **wait_options)

    def edit(self, prompt: str, images: Iterable[str], **options: Any) -> dict[str, Any]:
        """Image editing / multi-image composition: the same call with reference images."""
        return self.generate(prompt, images=images, **options)


def download(url: str, path: str) -> str:
    with requests.get(url, stream=True, timeout=120) as response:
        response.raise_for_status()
        with open(path, "wb") as file:
            for chunk in response.iter_content(65536):
                file.write(chunk)
    return path
