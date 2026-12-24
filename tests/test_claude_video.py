"""Şəbəkəsiz testlər: Google-a sorğu getmir, API açarı oxunmur."""
import contextlib, io, json, pathlib, sys, tempfile, unittest
from unittest import mock
from urllib.error import HTTPError

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "claude" / "skills" / "video"))
import video

OK = {"status": "completed", "usage": {"total_tokens": 1},
      "steps": [{"type": "model_output", "content": [{"type": "text", "text": "cavab"}]}]}
URL = "https://youtu.be/abcdefghijk"


class VideoTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        p = mock.patch.object(video, "CACHE", tmp.name); p.start(); self.addCleanup(p.stop)

    def run_tool(self, plan, *args, url=URL, key="k" * 40):
        sent, out, code = [], io.StringIO(), 0
        def fake(request, timeout):
            sent.append(json.loads(request.data)); step = plan[len(sent) - 1]
            if step == "ok": return io.BytesIO(json.dumps(OK).encode())
            if step == "timeout": raise TimeoutError("timed out")
            raise HTTPError("u", step, "", {}, io.BytesIO(json.dumps({"error": {"message": "xəta " + key}}).encode()))
        with mock.patch.object(video, "urlopen", fake), \
             mock.patch.object(video.subprocess, "run", return_value=mock.Mock(stdout=key)), \
             mock.patch.object(sys, "argv", ["video.py", url, *args]), \
             contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try: video.main()
            except SystemExit as e: code = e.code
        return sent, code, out.getvalue()

    def test_falls_through_models(self):
        sent, code, out = self.run_tool([429, 503, "ok"])
        self.assertEqual([s["model"] for s in sent], video.MODELS[:3]); self.assertEqual(code, 0); self.assertIn("cavab", out)

    def test_timeout_moves_on(self):
        sent, code, _ = self.run_tool(["timeout", "ok"]); self.assertEqual((len(sent), code), (2, 0))

    def test_all_fail_returns_75(self):
        sent, code, _ = self.run_tool([429, 429, 503, 404]); self.assertEqual((len(sent), code), (4, 75))

    def test_bad_request_stops_and_hides_key(self):
        sent, code, _ = self.run_tool([400]); self.assertEqual(len(sent), 1)
        self.assertIn("ALINMADI", code); self.assertNotIn("k" * 40, code)

    def test_cache_and_fresh(self):
        self.run_tool(["ok"], "sual")
        self.assertEqual(self.run_tool([], "sual")[0], [])
        self.assertEqual(len(self.run_tool(["ok"], "sual", "--fresh")[0]), 1)

    def test_processing_modes(self):
        self.assertEqual(self.run_tool(["ok"])[0][0]["input"][1]["processing"], "auto")
        clip = self.run_tool(["ok"], "--start", "10:00", "--end", "12:00")[0][0]["input"][1]["processing"]
        self.assertEqual(clip, {"type": "static", "start_offset": "600s", "end_offset": "720s"})

    def test_reversed_range_and_short_key_send_nothing(self):
        self.assertEqual(self.run_tool([], "--start", "9:00", "--end", "2:00")[0], [])
        self.assertEqual(self.run_tool([], key="qisa")[0], [])

    def test_urls(self):
        for u in ("https://www.youtube.com/watch?v=abcdefghijk&t=10s", "https://youtube.com/watch?app=desktop&v=abcdefghijk",
                  "https://youtu.be/abcdefghijk?si=x", "https://www.youtube.com/shorts/abcdefghijk"):
            self.assertEqual(video.YT.match(u).group(1), "abcdefghijk", u)
        for u in ("https://example.com/watch?v=abcdefghijk", "https://evil.com/youtube.com/watch?v=abcdefghijk", "file:///etc/passwd"):
            self.assertEqual(self.run_tool([], url=u)[0], [], u)


if __name__ == "__main__":
    unittest.main()
