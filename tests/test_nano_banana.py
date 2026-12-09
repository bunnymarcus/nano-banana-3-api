import time
import unittest
from unittest.mock import patch

from nano_banana import NanoBanana, NanoBananaError


class FakeResponse:
    def __init__(self, data, status=200):
        self._data = data
        self.status_code = status
        self.text = str(data)

    def json(self):
        return self._data


class FakeSession:
    def __init__(self, responses):
        self.headers = {}
        self.calls = []
        self.responses = list(responses)

    def request(self, method, url, timeout=None, **kwargs):
        self.calls.append((method, url, timeout, kwargs))
        return self.responses.pop(0)


class TestNanoBanana(unittest.TestCase):
    def make_client(self, responses):
        client = NanoBanana(api_key="test-key")
        client.session = FakeSession(responses)
        return client

    def test_missing_key_raises(self):
        with patch.dict("os.environ", {}, clear=True):
            with self.assertRaises(NanoBananaError):
                NanoBanana(api_key="")

    def test_submit_sends_payload_and_idempotency_header(self):
        client = self.make_client([FakeResponse({"task_uuid": "t1", "status": "pending"})])
        out = client.submit("a cat", images=["aGVsbG8="], idempotency_key="k-1")
        self.assertEqual(out["task_uuid"], "t1")
        method, url, timeout, kwargs = client.session.calls[0]
        self.assertEqual(method, "POST")
        self.assertTrue(url.endswith("/generate"))
        self.assertEqual(timeout, 30.0)
        self.assertEqual(
            kwargs["json"],
            {
                "prompt": "a cat",
                "model": "pro",
                "quality": "standard",
                "aspect_ratio": "auto",
                "images": ["aGVsbG8="],
            },
        )
        self.assertEqual(kwargs["headers"], {"Idempotency-Key": "k-1"})

    def test_wait_polls_until_completed(self):
        client = self.make_client(
            [
                FakeResponse({"status": "running"}),
                FakeResponse({"status": "completed", "result_image_url": "https://x/img.png"}),
            ]
        )
        with patch.object(time, "sleep", lambda _s: None):
            out = client.wait("t9", timeout=10, poll_every=0)
        self.assertEqual(out["result_image_url"], "https://x/img.png")
        self.assertEqual(len(client.session.calls), 2)

    def test_http_error_raises_with_status_and_detail(self):
        client = self.make_client([FakeResponse({"detail": "bad key"}, status=401)])
        with self.assertRaises(NanoBananaError) as ctx:
            client.status("t1")
        self.assertEqual(ctx.exception.status_code, 401)
        self.assertEqual(ctx.exception.code, "bad key")


if __name__ == "__main__":
    unittest.main()
