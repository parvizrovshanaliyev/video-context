import tempfile
import unittest
from pathlib import Path
import sys
import os
import subprocess
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from video_context import validate_source,child_env,import_video,Closed

class BoundaryTest(unittest.TestCase):
    def test_import_preserves_original_and_refreshes_changed_content(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);inbox=root/'inbox';inbox.mkdir();source=root/'explicit.mp4'
            source.write_bytes(b'first synthetic video')
            first=import_video(source,inbox)
            self.assertEqual(source.read_bytes(),first.read_bytes())
            self.assertEqual(import_video(source,inbox),first)
            source.write_bytes(b'changed synthetic video')
            second=import_video(source,inbox)
            self.assertNotEqual(first,second)
            self.assertEqual(first.read_bytes(),b'first synthetic video')
            self.assertEqual(second.read_bytes(),source.read_bytes())
    def test_downloader_launcher_ignores_user_configuration(self):
        root=Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as d:
            config=Path(d)/'yt-dlp';config.mkdir()
            (config/'config').write_text('--definitely-not-a-valid-option\n')
            result=subprocess.run([str(root/'scripts/bin/yt-dlp')],env={**os.environ,'XDG_CONFIG_HOME':d},capture_output=True,text=True)
            self.assertEqual(result.returncode,2,result.stderr)
            self.assertIn('You must provide at least one URL',result.stderr)
            self.assertNotIn('no such option',result.stderr)
    def test_instagram_tracking_is_removed(self):
        self.assertEqual(validate_source('https://www.instagram.com/reel/Example/?utm_source=tracking&avpt=opaque',Path('/tmp/inbox')),'https://www.instagram.com/reel/Example/')
    def test_youtube_id_is_preserved(self):
        self.assertEqual(validate_source('https://www.youtube.com/watch?v=jNQXAC9IVRw&list=playlist',Path('/tmp/inbox')),'https://www.youtube.com/watch?v=jNQXAC9IVRw')
    def test_channel_and_playlist_urls_cannot_expand_input_scope(self):
        for url in ['https://www.youtube.com/@channel','https://www.youtube.com/playlist?list=example','https://www.youtube.com/watch?v=bad','https://youtu.be/','https://www.instagram.com/reel/id/other/']:
            with self.assertRaises(Closed):validate_source(url,Path('/tmp/inbox'))
        self.assertEqual(validate_source('https://youtu.be/jNQXAC9IVRw?si=tracking',Path('/tmp/inbox')),'https://youtu.be/jNQXAC9IVRw')
    def test_private_network_and_arbitrary_hosts_are_rejected(self):
        for url in ['http://127.0.0.1/video.mp4','https://169.254.169.254/','https://example.com/','https://instagram.com.evil.example/reel/id/']:
            with self.assertRaises(Closed):validate_source(url,Path('/tmp/inbox'))
    def test_embedded_credentials_are_rejected(self):
        with self.assertRaises(Closed):validate_source('https://user:secret@instagram.com/reel/id/',Path('/tmp/inbox'))
    def test_local_video_must_be_in_inbox(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'clip.mp4';path.write_bytes(b'synthetic')
            with self.assertRaises(Closed):validate_source(str(path),Path(d)/'inbox')
    def test_symlink_into_photos_library_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);inbox=root/'inbox';inbox.mkdir();library=root/'Synthetic.photoslibrary';library.mkdir();target=library/'clip.mp4';target.write_bytes(b'synthetic');(inbox/'clip.mp4').symlink_to(target)
            with self.assertRaises(Closed):validate_source(str(inbox/'clip.mp4'),inbox)
    def test_explicit_local_inbox_video_is_allowed(self):
        with tempfile.TemporaryDirectory() as d:
            inbox=Path(d);path=inbox/'clip.mp4';path.write_bytes(b'synthetic')
            self.assertEqual(validate_source(str(path),inbox),str(path.resolve()))
    def test_optional_cloud_keys_and_browser_sessions_are_not_inherited(self):
        source={'OPENAI_API_KEY':'synthetic-secret','TWELVELABS_API_KEY':'synthetic-secret','YTDLP_COOKIES_FROM_BROWSER':'chrome','YTDLP_COOKIES':'secret-file','HF_TOKEN':'synthetic-secret','PATH':'/usr/bin'}
        env=child_env(source,Path('/fixture/project'),Path('/fixture/state'),Path('/fixture/ffmpeg'))
        for key in source:
            if key!='PATH':self.assertNotIn(key,env)
        self.assertEqual(env['MCP_WRITE_SIDECARS'],'0');self.assertEqual(env['MCP_ALLOW_PRIVATE_URLS'],'0')
