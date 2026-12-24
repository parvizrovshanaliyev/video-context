"""Small input/privacy boundary around the installed upstream video engine."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlparse,urlunparse,parse_qs,urlencode

ROOT=Path(__file__).resolve().parents[1]
STATE=Path.home()/'Library/Application Support/VideoContext'

class Closed(Exception):
    pass

def validate_source(source,inbox):
    parsed=urlparse(source)
    if parsed.scheme in ('http','https'):
        if parsed.scheme!='https' or parsed.username or parsed.password or parsed.port not in (None,443):raise Closed('PUBLIC_HTTPS_VIDEO_URL_REQUIRED')
        host=(parsed.hostname or '').lower()
        if host not in {'instagram.com','www.instagram.com','youtube.com','www.youtube.com','m.youtube.com','youtu.be'}:raise Closed('UNSUPPORTED_VIDEO_HOST')
        query=''
        if host.endswith('youtube.com') and parsed.path=='/watch':
            video=parse_qs(parsed.query).get('v',[''])[0]
            if not re.fullmatch(r'[A-Za-z0-9_-]{11}',video):raise Closed('YOUTUBE_VIDEO_ID_REQUIRED')
            query=urlencode({'v':video})
        elif host=='youtu.be':
            if not re.fullmatch(r'/[A-Za-z0-9_-]{11}/?',parsed.path):raise Closed('YOUTUBE_VIDEO_LINK_REQUIRED')
        elif host.endswith('youtube.com'):
            if not re.fullmatch(r'/(shorts|embed|live)/[A-Za-z0-9_-]{11}/?',parsed.path):raise Closed('YOUTUBE_VIDEO_LINK_REQUIRED')
        elif host.endswith('instagram.com') and not re.fullmatch(r'/(reel|reels|p)/[A-Za-z0-9_-]+/?',parsed.path):raise Closed('INSTAGRAM_VIDEO_LINK_REQUIRED')
        return urlunparse(('https',host,parsed.path,'',query,''))
    if parsed.scheme:raise Closed('UNSUPPORTED_SOURCE_SCHEME')
    path=Path(source).expanduser().resolve()
    if any(p.lower().endswith('.photoslibrary') for p in path.parts):raise Closed('PHOTOS_LIBRARY_INPUT_PROHIBITED')
    if not path.is_relative_to(Path(inbox).resolve()):raise Closed('LOCAL_INPUT_REQUIRES_INBOX')
    if path.suffix.lower() not in {'.mp4','.mov','.webm','.mkv','.m4v'} or not path.is_file():raise Closed('LOCAL_VIDEO_FILE_REQUIRED')
    return str(path)

def child_env(environment,root,state,ffmpeg):
    env=dict(environment)
    for key in list(env):
        if key.startswith(('OPENAI_','TWELVELABS_','YTDLP_COOKIES')) or key in {'HF_TOKEN','HUGGING_FACE_HUB_TOKEN','WHISPER_HF_MODEL'}:env.pop(key,None)
    env.update({'PATH':str(root/'scripts/bin')+os.pathsep+str(root/'work/bin')+os.pathsep+str(root/'.venv/bin')+os.pathsep+str(root/'work/tools/node/bin')+os.pathsep+env.get('PATH',''),
                'FFMPEG_BIN':str(ffmpeg),'WHISPER_BIN':str(root/'.venv/bin/whisper-ctranslate2'),
                'WHISPER_MODEL':'base','WHISPER_DEVICE':'cpu','WHISPER_COMPUTE':'int8',
                'MCP_WRITE_SIDECARS':'0','MCP_ALLOW_PRIVATE_URLS':'0','MCP_CACHE_DIR':str(state/'cache'),
                'HF_HOME':str(state/'models'),'HF_HUB_DISABLE_IMPLICIT_TOKEN':'1','HF_HUB_DISABLE_TELEMETRY':'1',
                'DO_NOT_TRACK':'1','ANONYMIZED_TELEMETRY':'false','TMPDIR':str(state/'tmp')})
    return env

def setup():
    os.umask(0o077)
    for d in [STATE,*[STATE/x for x in ['inbox','runs','logs','tmp','cache','models']]]:d.mkdir(parents=True,exist_ok=True,mode=0o700)

def import_video(source,inbox):
    source=Path(source).expanduser().resolve()
    if any(p.lower().endswith('.photoslibrary') for p in source.parts):raise Closed('PHOTOS_LIBRARY_INPUT_PROHIBITED')
    if not source.is_file() or source.suffix.lower() not in {'.mp4','.mov','.webm','.mkv','.m4v'}:raise Closed('LOCAL_VIDEO_FILE_REQUIRED')
    if source.stat().st_size>2*2**30:raise Closed('LOCAL_VIDEO_EXCEEDS_2_GIB')
    with source.open('rb') as stream:name=hashlib.file_digest(stream,'sha256').hexdigest()+source.suffix.lower()
    target=Path(inbox)/name
    if not target.exists():shutil.copyfile(source,target)
    return target

def parse_time(value):
    if not re.fullmatch(r'\d+(:[0-5]?\d){0,2}',value):raise argparse.ArgumentTypeError('use SS, MM:SS or HH:MM:SS')
    total=0
    for part in value.split(':'):total=total*60+int(part)
    return total

def clock(value):
    minutes,rest=divmod(int(value),60);hours,minutes=divmod(minutes,60)
    return f'{hours:02d}:{minutes:02d}:{rest:02d}'

def sample_times(start,end,count):
    if end is None or end==start:return [float(start)]
    if end<start:raise Closed('END_BEFORE_START')
    if count==1:return [(start+end)/2]
    return [round(start+(end-start)*i/(count-1),2) for i in range(count)]

# Portrait clips (Reels, Shorts) are 1080 wide and up to 1920 tall, so limit their width instead of height.
STREAM_FORMAT='/'.join(f'{kind}{limit}[protocol^=https]' for limit in ('[aspect_ratio<1][width<=1080]','[height<=1080]') for kind in ('bv*','b'))

def stream_url(source,env):
    """Resolve one direct video stream; nothing but the requested moments is fetched."""
    result=subprocess.run([str(ROOT/'scripts/bin/yt-dlp'),'--quiet','--no-warnings','--no-playlist','-f',STREAM_FORMAT,'-g','--',source],env=env,capture_output=True,text=True,timeout=90)
    url=(result.stdout.strip().splitlines() or [''])[0];parsed=urlparse(url);host=(parsed.hostname or '').lower()
    if result.returncode or not url:raise Closed('VIDEO_STREAM_UNAVAILABLE')
    if parsed.scheme!='https' or not host.endswith(('.googlevideo.com','.cdninstagram.com','.fbcdn.net')):raise Closed('UNEXPECTED_STREAM_HOST')
    return url

def grab_frames(media,times,folder,ffmpeg,env,width):
    folder.mkdir(mode=0o700)
    def grab(value):
        target=folder/f"frame-{clock(value).replace(':','')}-{int(value*100)%100:02d}.jpg"
        subprocess.run([str(ffmpeg),'-nostdin','-loglevel','error','-ss',str(value),'-i',media,'-frames:v','1','-vf',f"scale='min({width},iw)':-2",'-q:v','3','-y',str(target)],env=env,capture_output=True,timeout=60)
        return {'time':clock(value),'path':str(target)} if target.is_file() and target.stat().st_size else None
    with ThreadPoolExecutor(4) as pool:return [frame for frame in pool.map(grab,times) if frame]

def main():
    setup();parser=argparse.ArgumentParser(description='Local boundary around mcp-video-analyzer; no cloud keys or cookies inherited.')
    sub=parser.add_subparsers(dest='command',required=True)
    sub.add_parser('doctor')
    analyze=sub.add_parser('analyze');analyze.add_argument('source');analyze.add_argument('--detail',choices=['brief','standard','detailed'],default='standard');analyze.add_argument('--max-frames',type=int,default=6);analyze.add_argument('--language')
    moments=sub.add_parser('frames',help='exact frames from a moment or range');moments.add_argument('source');moments.add_argument('--start',type=parse_time,required=True);moments.add_argument('--end',type=parse_time);moments.add_argument('--count',type=int,default=4);moments.add_argument('--width',type=int,default=1280)
    ingest=sub.add_parser('import');ingest.add_argument('path')
    args=parser.parse_args()
    try:
        if args.command=='import':
            target=import_video(args.path,STATE/'inbox')
            print(json.dumps({'imported_video_path':str(target),'original_preserved':True}));return 0
        import imageio_ffmpeg
        ffmpeg=ROOT/'work/bin/ffmpeg';ffmpeg.parent.mkdir(parents=True,exist_ok=True)
        if not ffmpeg.exists():ffmpeg.symlink_to(imageio_ffmpeg.get_ffmpeg_exe())
        env=child_env(os.environ,ROOT,STATE,ffmpeg)
        engine=ROOT/'node_modules/mcp-video-analyzer/dist/index.js'
        if args.command=='doctor':
            metadata=json.loads((ROOT/'node_modules/mcp-video-analyzer/package.json').read_text())
            print(json.dumps({'engine':'mcp-video-analyzer','engine_version':metadata['version'],'node_available':bool(shutil.which('node',path=env['PATH'])),'ffmpeg_ready':ffmpeg.exists(),'yt_dlp_ready':(ROOT/'.venv/bin/yt-dlp').is_file(),'local_whisper_ready':(ROOT/'.venv/bin/whisper-ctranslate2').is_file(),'cloud_api_fallback_enabled':False,'browser_session_access_enabled':False,'models_preloaded':any((STATE/'models').rglob('model.bin'))},indent=2));return 0
        source=validate_source(args.source,STATE/'inbox')
        if args.command=='frames':
            if not 1<=args.count<=12:raise Closed('COUNT_MUST_BE_1_TO_12')
            if not 320<=args.width<=1920:raise Closed('WIDTH_MUST_BE_320_TO_1920')
            times=sample_times(args.start,args.end,args.count)
            media=stream_url(source,env) if source.startswith('https://') else source
            run=STATE/'runs'/hashlib.sha256((source+str(time.time_ns())).encode()).hexdigest()[:16];run.mkdir(mode=0o700)
            frames=grab_frames(media,times,run/'frames',ffmpeg,env,args.width)
            if not frames:raise Closed('NO_FRAMES_EXTRACTED')
            print(json.dumps({'status':'ready' if len(frames)==len(times) else 'partial','requested':len(times),'frames':frames,'cloud_upload_used':False,'browser_cookies_used':False},ensure_ascii=False,indent=2));return 0
        if not 1<=args.max_frames<=12:raise Closed('MAX_FRAMES_MUST_BE_1_TO_12')
        run_id=hashlib.sha256((source+str(time.time_ns())).encode()).hexdigest()[:16]
        run=STATE/'runs'/run_id;run.mkdir(mode=0o700)
        cmd=[str(ROOT/'work/tools/node/bin/node'),str(engine),'analyze',source,'--detail',args.detail,'--max-frames',str(args.max_frames),'--ocr-language','eng','--out',str(run/'frames')]
        if args.language:cmd+=['--language',args.language]
        with (run/'engine-stderr.log').open('w') as log:
            result=subprocess.run(cmd,env=env,stdout=subprocess.PIPE,stderr=log,text=True,timeout=600)
        (run/'engine-output.json').write_text(result.stdout)
        if result.returncode:raise Closed('UPSTREAM_ANALYSIS_FAILED_DIAGNOSTIC_SAVED')
        try:data=json.loads(result.stdout)
        except Exception:raise Closed('UPSTREAM_OUTPUT_NOT_JSON') from None
        frames=data.get('frames') or [];transcript=data.get('transcript') or []
        summary={'status':'ready' if frames and transcript else 'partial','transcript_segments':len(transcript),'frame_count':len(frames),'last_frame_time':frames[-1].get('time') if frames else None,'ocr_items':len(data.get('ocrResults') or []),'metadata_available':bool(data.get('metadata')),'cloud_upload_used':False,'browser_cookies_used':False,'report_path':str(run/'engine-output.json'),'warnings':data.get('warnings',[])}
        (run/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2));print(json.dumps(summary,ensure_ascii=False,indent=2));return 0
    except Closed as e:print(json.dumps({'error':str(e)}));return 1
    except subprocess.TimeoutExpired:print(json.dumps({'error':'ANALYSIS_TIMEOUT_DIAGNOSTIC_SAVED'}));return 1
    except Exception as e:print(json.dumps({'error':'LOCAL_VIDEO_DIAGNOSTIC','type':type(e).__name__}));return 1

if __name__=='__main__':raise SystemExit(main())
