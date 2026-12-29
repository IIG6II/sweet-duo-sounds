#!/usr/bin/env python3
"""Original system sounds: soft glass notes. Day is brighter and higher, night is lower, rounder and quieter."""
import numpy as np,pathlib,shutil,subprocess
from concurrent.futures import ThreadPoolExecutor
SR=48000; OUT=pathlib.Path.home()/'.local/share/sounds'
# (scale degree in E major pentatonic, start s, length s, level); degree 5 = one octave up
P=[0,2,4,7,9]
S={'desktop-login':([(0,0,2.2,.7),(2,.16,2.1,.7),(4,.32,2.0,.75),(5,.48,1.9,.8),(7,.68,2.2,.8)],1.0,1),
'desktop-logout':([(7,0,1.6,.7),(5,.16,1.6,.7),(4,.32,1.6,.65),(0,.50,2.0,.7)],.9,1),
'service-login':([(4,0,.7,.7),(7,.10,.9,.8)],.7,0),'service-logout':([(7,0,.7,.7),(4,.10,.9,.7)],.7,0),
'device-added':([(2,0,.5,.7),(5,.09,.8,.85)],.75,0),'device-removed':([(5,0,.5,.75),(2,.09,.8,.75)],.75,0),
'power-plug':([(0,0,.6,.7),(4,.08,.6,.7),(5,.16,1.0,.8)],.75,0),'power-unplug':([(5,0,.6,.7),(4,.08,.6,.7),(0,.16,1.0,.75)],.75,0),
'message-new-instant':([(5,0,.4,.8),(8,.09,.9,.75)],.8,0),'message-new-email':([(4,0,.5,.7),(6,.11,.5,.75),(8,.22,1.1,.7)],.8,0),
'dialog-information':([(5,0,1.0,.8)],.75,0),'dialog-question':([(3,0,.5,.7),(6,.13,1.0,.8)],.75,0),
'dialog-warning':([(4,0,.6,.8),(4,.17,1.0,.8)],.85,0),'dialog-warning-auth':([(4,0,.5,.8),(6,.14,.5,.75),(4,.28,1.0,.8)],.85,0),
'dialog-error':([(1,0,.6,.9),(0,.14,1.1,.9)],.9,0),'dialog-error-serious':([(1,0,.5,.9),(1,.15,.5,.9),(-2,.30,1.4,1)],1.0,0),
'battery-caution':([(4,0,.6,.8),(2,.15,1.0,.8)],.85,0),'battery-low':([(4,0,.5,.8),(2,.15,.5,.8),(0,.30,1.3,.9)],.95,0),
'completion-success':([(2,0,.4,.7),(4,.08,.5,.75),(7,.16,1.1,.8)],.8,0),'completion-partial':([(2,0,.5,.75),(4,.10,.9,.75)],.75,0),
'completion-fail':([(3,0,.5,.8),(1,.12,1.0,.8)],.8,0),'completion-rotation':([(4,0,.3,.6),(5,.07,.3,.65),(4,.14,.7,.6)],.7,0),
'outcome-success':([(0,0,.5,.7),(4,.09,.6,.75),(5,.18,.6,.8),(9,.27,1.3,.7)],.85,0),'outcome-failure':([(4,0,.5,.8),(2,.12,.5,.8),(-1,.26,1.2,.9)],.85,0),
'bell-window-system':([(5,0,.45,.8)],.55,0),'audio-volume-change':([(5,0,.18,.8)],.32,0),
'button-pressed':([(7,0,.10,.7)],.35,0),'button-pressed-modifier':([(4,0,.12,.7)],.35,0),'trash-empty':None,
'alarm-clock-elapsed':([(d,b*.95+t,.9,.8) for b in range(4) for d,t in((4,0),(7,.14),(5,.28))],.95,0),
'phone-incoming-call':([(d,b*1.5+t,1.0,.8) for b in range(3) for d,t in((0,0),(4,.15),(7,.30),(5,.45),(4,.60))],.95,0)}
L={'battery-full':'outcome-success','bell':'bell-window-system','complete-media-burn':'outcome-success','complete-media-error':'completion-partial','dialog-error-critical':'dialog-error-serious','game-over-loser':'outcome-failure','game-over-winner':'service-login','media-insert-request':'completion-rotation','message-attention':'outcome-success','message-contact-in':'completion-success','message-contact-out':'completion-fail','message-highlight':'completion-partial','message-sent-instant':'service-login','theme-demo':'desktop-login'}
T={'SweetDay':dict(label='Sweet Day',base=659.26,bright=1.0,tail=.9,verb=.16,level=.62),'SweetNight':dict(label='Sweet Night',base=440.0,bright=.45,tail=1.35,verb=.26,level=.50)}
def note(f,n,t):
    x=np.arange(n)/SR; k=n/SR; y=np.zeros(n)
    for m,a,d in((1,1,.30),(2.0,.28*t['bright'],.20),(2.76,.16*t['bright'],.10),(5.4,.07*t['bright'],.045)):
        if f*m<16000: y+=a*np.sin(2*np.pi*f*m*x)*np.exp(-x/(d*k*t['tail']))
    y+=.25*np.sin(2*np.pi*f*1.003*x)*np.exp(-x/(.3*k))            # slow shimmer
    a=int(.006*SR); y[:a]*=np.sin(np.linspace(0,np.pi/2,a))**2
    r=max(1,int(n*.25)); y[-r:]*=np.cos(np.linspace(0,np.pi/2,r))**2
    return y
def reverb(y,t,rng):
    n=int(.9*SR*t['tail']); out=[]
    for _ in range(2):
        ir=rng.standard_normal(n)*np.exp(-np.arange(n)/(SR*.2*t['tail']))
        ir=np.convolve(ir,np.ones(24)/24,'same'); ir/=np.sqrt((ir**2).sum())
        N=len(y)+n; out.append(np.fft.irfft(np.fft.rfft(y,N)*np.fft.rfft(ir,N),N))
    return np.stack(out,1)
def make(name,spec,t):
    rng=np.random.default_rng(7)
    if spec is None:                                                # trash: a falling run of small glass taps
        spec=([(9-i,.055*i+.012*(i%2),.35,.7-.04*i) for i in range(9)],.7,0)
    notes,lvl,pad=spec; n=int((max(s+l for _,s,l,_ in notes)+.02)*SR); y=np.zeros(n)
    for d,s,l,a in notes:
        o,i=divmod(d,5); q=note(t['base']*2**(o+P[i]/12),int(l*SR),t)*a; k=int(s*SR); y[k:k+len(q)]+=q
    if pad:                                                         # login and logout get a warm chord underneath
        x=np.arange(n)/SR; e=np.sin(np.pi*np.clip(x/x[-1],0,1))**1.2
        y+=.16*e*sum(np.sin(2*np.pi*t['base']/2*r*x*(1+c)) for r in(1,1.5,2) for c in(-.0012,.0012))
    short=n<.3*SR; w=np.zeros((n,2))+y[:,None]
    if not short: v=reverb(y,t,rng); w=np.vstack([w,np.zeros((len(v)-n,2))])+t['verb']*v
    f=int(.03*SR) if short else int(.25*SR); w[-f:]*=np.linspace(1,0,f)[:,None]**2
    return w/np.abs(w).max()*t['level']*lvl
def job(a):
    th,name,spec=a; w=make(name,spec,T[th])
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','libvorbis','-q:a','5','-f','ogg',str(OUT/th/'stereo'/f'{name}.oga')],input=w.astype('<f4').tobytes(),check=True)
def build():
    for th,t in T.items():
        d=OUT/th
        if d.exists(): shutil.rmtree(d)
        (d/'stereo').mkdir(parents=True)
        (d/'index.theme').write_text(f"[Sound Theme]\nName={t['label']}\nComment=Soft glass notes to go with {t['label']}\nInherits=ocean\nDirectories=stereo\nExample=theme-demo\n\n[stereo]\nOutputProfile=stereo\n")
        for a,b in L.items(): (d/'stereo'/f'{a}.oga').symlink_to(f'{b}.oga')
    with ThreadPoolExecutor(4) as ex: list(ex.map(job,[(th,n,s) for th in T for n,s in S.items()]))
    print('sounds built')
if __name__=='__main__': build()
