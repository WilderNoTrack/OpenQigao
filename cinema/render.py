"""Render a movie directly from the 3D campus. TCP loopback carries uncompressed RGB; temporal supersampling is performed before lossless encoding."""
from pathlib import Path
import os,time,sys,shutil,subprocess as sp,socket,argparse,math,json
import numpy as np
import cv2
import story

root=Path(__file__).resolve().parent
godot=os.getenv("GODOT","godot")
ffmpeg=os.getenv("FFMPEG","ffmpeg")
p=argparse.ArgumentParser()
p.add_argument('tag')
p.add_argument('--portrait',action='store_true')
p.add_argument('--width',type=int,default=3840)
p.add_argument('--fps',type=int,default=24)
p.add_argument('--samples',type=int,default=3)
p.add_argument('--ids',default="all")
p.add_argument('--hq',action='store_true')
p.add_argument('--resume',action='store_true')
p.add_argument('--draft',action='store_true')
p.add_argument('--limit',default=0,type=int)
p.add_argument('--shutter',default=.51,type=float)
p.add_argument('--offset',default=0,type=int)
p.add_argument('--shift',action='store_true')
a=p.parse_args()
if a.portrait:import vertical as story
W,H,F,S=a.width,round(a.width*(16/9 if a.portrait else 9/16)),a.fps,a.samples
out=(root/'render'/a.tag).resolve()
out.mkdir(exist_ok=True,parents=True)
assert W%8==0 and H%2==0 and S>0
def basename(i,s):return f'{i:02d}_{s["name"]}'
def main():
    start=time.perf_counter()
    ids=[str(i) for i,s in enumerate(story.cuts,1) if (a.ids=="all" or s['name'] in a.ids.split(',') or str(i) in a.ids.split(',')) and not(a.resume and (out/(basename(i,s)+'.mkv')).exists())]
    if not ids:return
    # Integrate a finite shutter duration with midpoint samples.
    shots=story.compile(root,ids,F,'render',S,a.shutter)
    for shot in shots:
        shot['seq']=shot['seq'][a.offset*S:]
        if a.limit:shot['seq']=shot['seq'][:a.limit*S]
        assert len(shot['seq'])
    (root/'film'/'path.json').write_text(json.dumps(shots,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    (out/('shoot_'+ids[0]+'.json')).write_text(json.dumps({'arguments':vars(a),'shots':[{k:v for k,v in s.items() if k!='seq'} for s in shots]},ensure_ascii=False,indent=1),encoding='utf8')
    frames=sum(len(s['seq'])//S for s in shots)
    info=sp.STARTUPINFO(); info.dwFlags|=sp.STARTF_USESHOWWINDOW; info.wShowWindow=sp.SW_HIDE
    opts=dict(startupinfo=info,creationflags=sp.CREATE_NO_WINDOW)
    print('CAPTURE',out,W,H,F,S,'frames',frames,'engine',godot,flush=True)
    cv2.setNumThreads(4)
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as server:
        server.bind(('127.0.0.1',0))
        server.listen(1)
        server.settimeout(1.)
        logfile=(out/'engine.log').resolve()
        command=[godot,'--path',str(root/'film'),'--position','-4900,-2700','--resolution','960x540','--audio-driver','Dummy','--disable-vsync','--fixed-fps',str(F*S),'--log-file',str(logfile),'--',f'w={W}',f'h={H}',f'port={server.getsockname()[1]}',f's={S}',f'dir={out}']
        if a.hq:command+=['hq']
        if a.shift:command+=['shift']
        with sp.Popen(command,cwd=root/'film',**opts) as proc:
            try:
                for _ in range(100):
                    try:conn,addr=server.accept();break
                    except TimeoutError:
                        if proc.poll()!=None:raise RuntimeError(logfile.read_text(encoding='utf8')[-1300:])
                else:raise TimeoutError('No frames received. Check '+str(logfile))
                print('engine online',round(time.perf_counter()-start,1),flush=True)
                conn.settimeout(70.)
                conn.setsockopt(socket.SOL_SOCKET,socket.SO_RCVBUF,8*1024*1024)
                buf=np.empty((H,W,3),np.uint8)
                accum=np.empty((H,W,3),np.uint16) if S>1 else None
                dest=np.empty_like(buf) if S>1 else buf
                n=0
                with conn:
                    for shot in shots:
                        shot_id=basename(shot['index'],shot)
                        path=out/(shot_id+'.mkv')
                        tmp=out/(shot_id+'.wip.mkv')
                        settings=['-c:v','libx264rgb','-pix_fmt','rgb24','-crf','0','-preset','ultrafast','-color_range','pc','-g','48','-threads','5']
                        if a.draft:settings=['-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-colorspace','bt709','-preset','veryfast','-crf','13','-threads','5']
                        cmd=[ffmpeg,'-nostdin','-hide_banner','-loglevel','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate',str(F),'-i','pipe:0','-an',*settings,'-y',str(tmp)]
                        frame_count=len(shot['seq'])//S
                        print('shot',shot_id,frame_count,flush=True)
                        t1=time.perf_counter()
                        with sp.Popen(cmd,stdin=sp.PIPE,**opts,bufsize=1024*1024) as encoder:
                            for j in range(frame_count):
                                for sub in range(S):
                                    data=memoryview(buf).cast('B')
                                    while len(data):
                                        l=conn.recv_into(data)
                                        if l==0:raise RuntimeError(f'stopped at {shot_id} {j}#{sub}')
                                        data=data[l:]
                                    if S==1:break
                                    if sub==0:np.copyto(accum,buf)
                                    else:cv2.add(accum,buf,accum,dtype=cv2.CV_16U)
                                if S>1:cv2.convertScaleAbs(accum,dest,alpha=1./S)
                                block=memoryview(dest).cast('B')
                                for p0 in range(0,len(block),1024*1024):
                                    encoder.stdin.write(block[p0:p0+1024*1024])
                                n+=1
                                if (j+1)%48==0:
                                    print(f'{shot_id} {j+1}/{frame_count}  [{n}/{frames}]  {(j+1)/(time.perf_counter()-t1):.2f}fps  elapsed {time.perf_counter()-start:.1f}s',flush=True)
                            encoder.stdin.close()
                            if encoder.wait(timeout=70.)!=0:raise RuntimeError(shot_id+' lossless compression failed')
                        check=cv2.VideoCapture(str(tmp))
                        count,w,h=[round(check.get(k)) for k in (7,3,4)]
                        check.release()
                        if (count,w,h)!=(frame_count,W,H):raise RuntimeError(f"Unexpected stream length {count} {frame_count} {w} {h}")
                        tmp.replace(path)
                        print(f'OK {path.name} {path.stat().st_size/1e6:.1f}MB {time.perf_counter()-t1:.1f}s',flush=True)
                if proc.wait(timeout=45)!=0:raise RuntimeError('Godot error')
            finally:
                if proc.poll()==None:proc.terminate()
    print(f'FINISHED {n} frames, {time.perf_counter()-start:.1f}s',flush=True)
if __name__=='__main__':main()
