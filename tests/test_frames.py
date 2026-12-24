import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import argparse
import video_context as vc

class FramesTest(unittest.TestCase):
    def test_times(self):
        self.assertEqual(vc.parse_time('1:02:03'),3723);self.assertEqual(vc.parse_time('10:33'),633)
        for bad in ['-5','1:99','abc','10:00;ls']:
            with self.assertRaises(argparse.ArgumentTypeError):vc.parse_time(bad)
        self.assertEqual(vc.sample_times(5,None,4),[5.0]);self.assertEqual(vc.sample_times(0,10,3),[0,5,10])
        with self.assertRaises(vc.Closed):vc.sample_times(10,5,2)
    def test_stream_host_is_restricted(self):
        def answer(url,code=0):return mock.patch.object(vc.subprocess,'run',return_value=mock.Mock(returncode=code,stdout=url+'\n'))
        with answer('https://rr1.googlevideo.com/x'):self.assertTrue(vc.stream_url('https://youtu.be/abcdefghijk',{}))
        for url in ['https://evil.example/x','http://rr1.googlevideo.com/x','https://googlevideo.com.evil.example/x','file:///etc/passwd']:
            with answer(url),self.assertRaises(vc.Closed):vc.stream_url('https://youtu.be/abcdefghijk',{})
        with answer('',1),self.assertRaises(vc.Closed):vc.stream_url('https://youtu.be/abcdefghijk',{})
    def test_format_covers_portrait_and_landscape(self):
        import yt_dlp
        def pick(*sizes):
            formats=[{'format_id':f'{w}x{h}','url':'https://x.googlevideo.com/v','ext':'mp4','protocol':'https','vcodec':'vp9','acodec':'none','width':w,'height':h,'aspect_ratio':round(w/h,2)} for w,h in sizes]
            with yt_dlp.YoutubeDL({'quiet':True}) as ydl:
                chosen=list(ydl.build_format_selector(vc.STREAM_FORMAT)({'formats':formats,'has_merged_format':False,'incomplete_formats':False}))
            return chosen[0]['format_id'] if chosen else None
        self.assertEqual(pick((720,1280),(1080,1920)),'1080x1920')
        self.assertEqual(pick((608,1080),(1080,1920),(2160,3840)),'1080x1920')
        self.assertEqual(pick((1280,720),(1920,1080),(3840,2160)),'1920x1080')
    def test_real_ffmpeg_on_synthetic_clip(self):
        import imageio_ffmpeg,os,subprocess
        ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
        with tempfile.TemporaryDirectory() as d:
            clip=Path(d)/'clip.mp4'
            subprocess.run([ffmpeg,'-loglevel','error','-f','lavfi','-i','testsrc=duration=4:size=640x360:rate=10','-pix_fmt','yuv420p',str(clip)],check=True)
            frames=vc.grab_frames(str(clip),[0.0,2.0,99.0],Path(d)/'frames',ffmpeg,dict(os.environ),1280)
            self.assertEqual([f['time'] for f in frames],['00:00:00','00:00:02'])
            self.assertNotEqual(Path(frames[0]['path']).read_bytes(),Path(frames[1]['path']).read_bytes())

if __name__=='__main__':unittest.main()
