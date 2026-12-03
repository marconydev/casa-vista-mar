export type Progress = {node: HTMLElement; start: number; end: number; apply: (p:number)=>void};
export type MotionBinder = (beats: Progress[], refresh:()=>void) => ()=>void;
const clamp=(v:number)=>Math.max(0,Math.min(1,v));
const segment=(p:number,a:number,b:number)=>clamp((p-a)/(b-a));
const smooth=(p:number)=>p*p*(3-2*p);
const val=(el:HTMLElement,key:string,value:number)=>el.style.setProperty(key,value.toFixed(5));
export function attachExperience(root:HTMLElement, binder?:MotionBinder){
 const q=<T extends HTMLElement=HTMLElement>(s:string)=>{const e=root.querySelector<T>(s); if(!e)throw new Error('Seletor ausente: '+s);return e;};
 const qa=<T extends HTMLElement=HTMLElement>(s:string)=>Array.from(root.querySelectorAll<T>(s));
 const videoType=q('.video-type'), hero=q('.hero'), expand=q('.expand-scene'), final=q('.final-scene'), gallery=q('.gallery-scroll'), track=q('.gallery-track'), win=q('.gallery-window'), sticky=q('.gallery-sticky');
 const menu=q<HTMLButtonElement>('#menu-toggle'), panel=q<HTMLElement>('#menu-panel');
 // V05.11: measure actual panel heights so even short viewports can read the
 // bottom of a chapter before it sticks. Native sticky supplies reversible scroll.
 const stackPanels=qa<HTMLElement>('#ambientes .editorial-gallery .editorial-spread');
 const measureStack=()=>stackPanels.forEach(e=>e.style.setProperty('--stack-panel-height',`${e.offsetHeight}px`));
 measureStack();
 const stackObserver=new ResizeObserver(measureStack);
 stackPanels.forEach(e=>stackObserver.observe(e));

 const videos=qa<HTMLVideoElement>('video[data-src]'), toggles=qa<HTMLButtonElement>('.motion-toggle');
 const reduced=matchMedia('(prefers-reduced-motion: reduce)'), wide=matchMedia('(min-width: 768px)');
 const cleanup: (()=>void)[]=[]; let paused=reduced.matches, destroyed=false, frame=0, unbind=()=>{}, beats:Progress[]=[];
 const visible=new Set<HTMLVideoElement>();
 const on=(el:EventTarget,type:string,fn:EventListener,opts?:AddEventListenerOptions)=>{el.addEventListener(type,fn,opts);cleanup.push(()=>el.removeEventListener(type,fn,opts));};
 // V05.1: menu only. Native CSS + Web Animations, shared by both entry points.
 let menuExpanded=false, menuAnimation:Animation|undefined;
 const motionAllowed=()=>!paused&&!reduced.matches;
 function settleMenu(){menuAnimation?.cancel();menuAnimation=undefined;panel.hidden=!menuExpanded;panel.inert=!menuExpanded;if(!menuExpanded||!motionAllowed())panel.classList.remove('menu-entering');}
 function menuOpen(open:boolean,restore=false){
  const wasVisible=!panel.hidden;
  const currentClip=wasVisible?getComputedStyle(panel).clipPath:'inset(0 0 100% 0 round 0 0 16px 16px)';
  menuAnimation?.cancel();menuAnimation=undefined;
  menuExpanded=open;menu.setAttribute('aria-expanded',String(open));
  if(!open&&(restore||panel.contains(document.activeElement)))menu.focus({preventScroll:true});
  panel.inert=!open;panel.classList.remove('menu-entering');
  if(!motionAllowed()||typeof panel.animate!=='function'){settleMenu();return;}
  if(open)panel.hidden=false;
  if(panel.hidden)return;
  if(open){void panel.offsetWidth;panel.classList.add('menu-entering');}
  const closed='inset(0 0 100% 0 round 0 0 16px 16px)',opened='inset(0 0 0% 0 round 0 0 16px 16px)';
  const animation=panel.animate([{clipPath:currentClip==='none'?opened:currentClip},{clipPath:open?opened:closed}],{duration:open?360:240,easing:open?'cubic-bezier(.22,1,.36,1)':'cubic-bezier(.4,0,.6,1)',fill:'both'});
  menuAnimation=animation;
  animation.onfinish=()=>{if(menuAnimation!==animation)return;settleMenu();};
 }
 on(menu,'click',()=>menuOpen(!menuExpanded));
 on(panel,'click',(event)=>{const link=(event.target as HTMLElement).closest<HTMLAnchorElement>('a');if(!link)return;const target=root.querySelector<HTMLElement>(link.hash);if(target){target.setAttribute('tabindex','-1');target.focus({preventScroll:true});}menuOpen(false);});
 on(document,'keydown',(event)=>{if((event as KeyboardEvent).key==='Escape'&&menuExpanded)menuOpen(false,true);});
 on(document,'click',(event)=>{const t=event.target as Node;if(menuExpanded&&!panel.contains(t)&&!menu.contains(t))menuOpen(false);});
 // V05.2: short editorial reveals; shared with the native preview. No new dependencies.
 // Split only text, preserving original whitespace, explicit line breaks and heading semantics.
 const textRestorers: (()=>void)[]=[];
 const activeText=new Map<Animation,HTMLElement>();
 const seenText=new WeakSet<HTMLElement>();
 function wrapInner(mask:HTMLElement){
  const inner=document.createElement('b');inner.className='kinetic-inner';
  while(mask.firstChild)inner.append(mask.firstChild);mask.append(inner);
  mask.classList.add('kinetic-mask');
  textRestorers.push(()=>{while(inner.firstChild)mask.insertBefore(inner.firstChild,inner);inner.remove();mask.classList.remove('kinetic-mask','kinetic-active');});
  return inner;
 }
 function splitWords(node:HTMLElement){
  const originals=Array.from(node.childNodes);
  originals.forEach(original=>{
   if(original.nodeType!==Node.TEXT_NODE)return;
   const fragment=document.createDocumentFragment(), replacement:Node[]=[];
   (original.textContent||'').split(/(\s+)/).filter(Boolean).forEach(word=>{
    let part:Node;
    if(/^\s+$/.test(word))part=document.createTextNode(word);
    else{const mask=document.createElement('i');mask.className='kinetic-mask';const inner=document.createElement('b');inner.className='kinetic-inner';inner.textContent=word;mask.append(inner);part=mask;}
    replacement.push(part);fragment.append(part);
   });
   if(!replacement.length)return;
   original.replaceWith(fragment);
   textRestorers.push(()=>{replacement[0].parentNode?.insertBefore(original,replacement[0]);replacement.forEach(n=>n.parentNode?.removeChild(n));});
  });
 }
 const textTargets=qa('#hero-title, #intro-title, #env-title, .house-facts h3, .editorial-copy h3, #air-title, #region-title, #feedback-title, .intro-copy, .gallery-heading p, .house-facts p, .editorial-copy p, .feedback p');
 textTargets.forEach(node=>{
  if(node.matches('#hero-title,#intro-title'))Array.from(node.children).forEach(mask=>wrapInner(mask as HTMLElement));
  else if(node.matches('h2,h3'))splitWords(node);
 });
 qa('.scene-caption h2,.final-caption h2').forEach(node=>{
  const inner=document.createElement('b');inner.className='kinetic-inner';while(node.firstChild)inner.append(node.firstChild);node.append(inner);
  textRestorers.push(()=>{while(inner.firstChild)node.insertBefore(inner.firstChild,inner);inner.remove();});
 });
 // V05.3A: gallery-only masks, one-shot reveals, no change to media bytes or text.
 const activePhotos=new Set<Animation>();
 const photoTargets=qa<HTMLElement>('.gallery-track .photo-window img, .gallery-track .photo-window video');
 function stopPhotos(){activePhotos.forEach(a=>a.cancel());activePhotos.clear();}
 const photoObserver=new IntersectionObserver(entries=>entries.forEach(entry=>{
  if(!entry.isIntersecting)return;
  const photo=entry.target as HTMLElement;photoObserver.unobserve(photo);
  if(!motionAllowed()||document.hidden||typeof photo.animate!=='function')return;
  const animation=photo.animate([{clipPath:'inset(100% 0 0 0 round 0px)'},{clipPath:'inset(0% 0 0 0 round 0px)'}],{duration:720,easing:'cubic-bezier(.22,1,.36,1)',fill:'backwards'});
  activePhotos.add(animation);animation.onfinish=animation.oncancel=()=>activePhotos.delete(animation);
 }),{threshold:.12});
 photoTargets.forEach(photo=>photoObserver.observe(photo));
 on(document,'visibilitychange',()=>{if(document.hidden)stopPhotos();});
 // V05.3B: show real video through SVG letter outlines, with accessible solid-text fallback.
 const typeVideo=q<HTMLVideoElement>('.video-type-art video');
 // A direct CSS image mask on a normal video, not a foreignObject. Switch only when mask is supported.
 const maskSupported=CSS.supports('mask-image','url("media/video-letter-mask.svg")')||CSS.supports('-webkit-mask-image','url("media/video-letter-mask.svg")');
 if(maskSupported)videoType.classList.add('type-mask-ready');
 on(typeVideo,'error',()=>videoType.classList.remove('type-mask-ready'));
 on(typeVideo,'playing',()=>{if(maskSupported)videoType.classList.add('type-mask-ready');});
 function stopText(){activeText.forEach((mask,animation)=>{mask.classList.remove('kinetic-active');animation.cancel();});activeText.clear();}
 function revealText(node:HTMLElement){
  if(seenText.has(node))return;seenText.add(node);
  if(!motionAllowed()||document.hidden||typeof node.animate!=='function')return;
  const units=Array.from(node.querySelectorAll<HTMLElement>('.kinetic-inner'));
  const isHero=node.id==='hero-title',isIntro=node.id==='intro-title',blur=node.id==='region-title';
  const duration=isHero?760:isIntro?640:520,stagger=isHero?105:isIntro?95:45;
  const easing='cubic-bezier(.22,1,.36,1)';
  const play=(target:HTMLElement,mask:HTMLElement,frames:Keyframe[],options:KeyframeAnimationOptions)=>{
   mask.classList.add('kinetic-active');const animation=target.animate(frames,{...options,fill:'backwards'});activeText.set(animation,mask);
   animation.onfinish=animation.oncancel=()=>{activeText.delete(animation);mask.classList.remove('kinetic-active');};
  };
  if(units.length){units.forEach((unit,i)=>play(unit,unit.parentElement!,[{transform:'translateY(112%)',opacity:0.6,...(blur?{filter:'blur(3px)'}:{})},{transform:'translateY(0)',opacity:1,...(blur?{filter:'blur(0px)'}:{})}],{duration,delay:i*stagger,easing}));}
  else play(node,node,[{transform:'translateY(6px)',opacity:.76},{transform:'translateY(0)',opacity:1}],{duration:380,easing});
 }
 // Trigger once on entry. Fast/reverse scroll and deep links never leave essential text hidden.
 const textObserver=new IntersectionObserver(entries=>{entries.forEach(entry=>{
  if(!entry.isIntersecting)return;const node=entry.target as HTMLElement;textObserver.unobserve(node);revealText(node);
 });},{threshold:0,rootMargin:'0px 0px -6% 0px'});
 textTargets.forEach(node=>textObserver.observe(node));
 on(document,'visibilitychange',()=>{if(document.hidden)stopText();});
 const places={pool:{name:'Piscina e área externa',image:'media/pool-wide.jpg',alt:'Piscina e cascata da casa',copy:'Piscina com cascata, junto à área de convivência.'},gourmet:{name:'Área gourmet',image:'media/grill-wide.jpg',alt:'Área coberta com churrasqueira e mesa',copy:'Área coberta com churrasqueira e mesa para reunir a família e os amigos.'},garage:{name:'Garagem e acesso',image:'media/aerial.jpg',alt:'Vista aérea do acesso de veículos ao lado da casa',copy:'Garagem com capacidade para até cinco veículos.'}};
 const airName=q('#air-name'),airImage=q<HTMLImageElement>('#air-image'),airCopy=q('#air-copy'),airInfo=q('.air-info');
 let selectedPlace:keyof typeof places='pool';
 const airThumbs=qa<HTMLButtonElement>('.air-thumbs button');
 const thumbItems={pool:[['pool-wide.jpg','Piscina e fachada'],['gourmet-wide.jpg','Vista superior da piscina e área gourmet'],['terrace.jpg','Área externa da casa']],gourmet:[['grill-wide.jpg','Churrasqueira e mesa'],['gourmet-wide.jpg','Área gourmet vista de cima'],['gourmet.jpg','Área gourmet coberta']],garage:[['aerial.jpg','Vista aérea e acesso'],['arrival.jpg','Fachada e acesso de veículos'],['house.jpg','Entrada da propriedade']]};
 function renderThumbs(key:keyof typeof places){thumbItems[key].forEach(([name,alt],i)=>{const b=airThumbs[i];b.dataset.photo='media/'+name;b.dataset.photoAlt=alt;const img=b.querySelector('img')!;img.src=b.dataset.photo;img.alt=alt;b.setAttribute('aria-pressed',String(i===0));});}
 renderThumbs('pool');
 airThumbs.forEach(b=>on(b,'click',()=>{stopAir();airImage.src=b.dataset.photo!;airImage.alt=b.dataset.photoAlt!;airThumbs.forEach(t=>t.setAttribute('aria-pressed',String(t===b)));if(motionAllowed())airAnimations=[airImage.animate([{opacity:.35},{opacity:1}],{duration:360,easing:'ease-out'})];}));
 let airAnimations:Animation[]=[];
 function stopAir(){airAnimations.forEach(a=>a.cancel());airAnimations=[];}
 const placeButtons=qa<HTMLButtonElement>('button[data-place]');
 function selectPlace(key:keyof typeof places){
  const item=places[key];if(!item||key===selectedPlace)return;selectedPlace=key;stopAir();
  airName.textContent=item.name;airImage.src=item.image;airImage.alt=item.alt;airCopy.textContent=item.copy;renderThumbs(key);
  placeButtons.forEach(b=>{const active=b.dataset.place===key;b.setAttribute('aria-pressed',String(active));if(b.classList.contains('hotspot'))b.textContent=active?'−':'+';});
  if(motionAllowed()&&!document.hidden&&typeof airInfo.animate==='function'){
   const easing='cubic-bezier(.22,1,.36,1)';
   airAnimations=[airName.animate([{opacity:.35,transform:'translateY(10px)'},{opacity:1,transform:'none'}],{duration:340,easing}),airImage.animate([{clipPath:'inset(0 100% 0 0 round 3px)'},{clipPath:'inset(0 0 0 0 round 3px)'}],{duration:460,easing}),airCopy.animate([{opacity:.45,transform:'translateY(5px)'},{opacity:1,transform:'none'}],{duration:360,easing})];
  }
 }
 on(document,'visibilitychange',()=>{if(document.hidden)stopAir();});
 placeButtons.forEach(b=>on(b,'click',()=>selectPlace(b.dataset.place as keyof typeof places)));

 const dialog=q<HTMLDialogElement>('#reserve-dialog');let reserveInvoker:HTMLElement|null=null;
 qa<HTMLButtonElement>('[data-reserve-open]').forEach(b=>on(b,'click',()=>{reserveInvoker=b;if(!dialog.open)dialog.showModal();}));
 on(q('.reserve-close'),'click',()=>dialog.close());on(dialog,'close',()=>reserveInvoker?.focus({preventScroll:true}));
 on(dialog,'click',e=>{if(e.target===dialog){const r=dialog.getBoundingClientRect(),p=e as MouseEvent;if(p.clientX<r.left||p.clientX>r.right||p.clientY<r.top||p.clientY>r.bottom)dialog.close();}});
 on(q('.reserve-form'),'submit',e=>e.preventDefault());
 const regional=q<HTMLImageElement>('#regional-image'),regionalFallback=q('#regional-fallback');
 let triedRemote=false;const regionError=()=>{if(!triedRemote){triedRemote=true;regional.src='https://upload.wikimedia.org/wikipedia/commons/2/2a/Praia_de_Jacum%C3%A3.jpg';return;}regional.hidden=true;regionalFallback.hidden=false;};on(regional,'error',regionError);
 if(regional.complete&&!regional.naturalWidth)regionError();

 const blocked = new Set<HTMLVideoElement>();
 const pending = new Set<HTMLVideoElement>();
 const playButton = document.createElement('button');

 playButton.type = 'button';
 playButton.className = 'mobile-video-play';
 playButton.textContent = '▶ Reproduzir vídeos';
 playButton.hidden = true;
 root.append(playButton);
 cleanup.push(() => playButton.remove());

 const canPlay = (v: HTMLVideoElement) =>
   !destroyed && motionAllowed() &&
   visible.has(v) && !document.hidden;

 function refreshButton() {
   playButton.hidden = !videos.some(
     v => canPlay(v) && blocked.has(v)
   );
 }

 videos.forEach(v => {
   v.defaultMuted = true;
   v.muted = true;
   v.playsInline = true;
   v.setAttribute('muted', '');
   v.setAttribute('playsinline', '');

   on(v, 'playing', () => {
     blocked.delete(v);
     refreshButton();
   });
   on(v, 'pause', () => {
     if (canPlay(v) && v.paused && !v.ended) {
       blocked.add(v);
       refreshButton();
     }
   });
 });

 function tryPlay(v: HTMLVideoElement, manual = false) {
   if (!canPlay(v) || pending.has(v) ||
       (!manual && blocked.has(v))) return;

   v.muted = true;
   if (!v.getAttribute('src')) v.src = v.dataset.src!;

   pending.add(v);
   v.play().then(() => blocked.delete(v))
   .catch((error: unknown) => {
     if (canPlay(v) &&
         (error as DOMException)?.name !== 'AbortError') {
       blocked.add(v);
     }
   }).finally(() => {
     pending.delete(v);
     if (!destroyed) refreshButton();
   });
 }

 function syncVideos() {
   videos.forEach(v => {
     if (canPlay(v)) {
       if (v.paused) tryPlay(v);
     } else v.pause();
   });
   refreshButton();
 }

 on(playButton, 'click', () => {
   videos.filter(canPlay).forEach(v => tryPlay(v,true));
 });

 const observer=new IntersectionObserver(entries=>{entries.forEach(e=>{const v=e.target as HTMLVideoElement;if(e.isIntersecting)visible.add(v);else visible.delete(v);});syncVideos();},{threshold:.15});videos.forEach(v=>observer.observe(v));
 on(document,'visibilitychange',syncVideos);
 function updateToggles(){root.classList.toggle('menu-motion-disabled',!motionAllowed());if(!motionAllowed()){settleMenu();stopText();stopPhotos();stopAir();}toggles.forEach(b=>{b.disabled=reduced.matches;b.setAttribute('aria-pressed',String(paused||reduced.matches));b.textContent=reduced.matches?'Movimento reduzido':paused?'Retomar movimento':'Pausar movimento';});}
 function resetMotion(){final.classList.remove('cta-ready');root.classList.remove('motion-on');gallery.classList.remove('horizontal');[hero,expand,final,gallery,videoType].forEach(e=>{['--p','--expand','--caption','--distance','--gallery-height','--type-p','--type-out','--gallery-exit'].forEach(k=>e.style.removeProperty(k));});}
 function measure(){
  const y=window.scrollY;
  if(wide.matches&&!gallery.classList.contains('editorial-gallery')){gallery.classList.add('horizontal');const d=Math.max(0,track.scrollWidth-win.clientWidth);if(d>2){gallery.style.setProperty('--distance',`${d}px`);gallery.style.setProperty('--gallery-height',`${sticky.offsetHeight+d}px`);}else gallery.classList.remove('horizontal');}
  const top=(e:HTMLElement)=>e.getBoundingClientRect().top+y;
  const range=(e:HTMLElement,apply:(p:number)=>void):Progress=>({node:e,start:top(e),end:top(e)+Math.max(1,e.offsetHeight-(e.firstElementChild as HTMLElement).offsetHeight),apply});
  beats=[{node:hero,start:top(hero),end:top(hero)+hero.offsetHeight,apply:p=>val(hero,'--p',p)},range(expand,p=>{val(expand,'--expand',smooth(segment(p,0,.80)));val(expand,'--caption',smooth(segment(p,.42,.82)));}),range(final,p=>{val(final,'--expand',smooth(segment(p,.04,.78)));val(final,'--caption',smooth(segment(p,.48,.85)));final.classList.toggle('cta-ready',p>=.85);})];
  beats.splice(2,0,range(videoType,p=>{val(videoType,'--type-p',smooth(segment(p,0,.48)));val(videoType,'--type-out',smooth(segment(p,.78,1)));}));
  if(gallery.classList.contains('horizontal'))beats.splice(2,0,range(gallery,p=>{val(gallery,'--p',segment(p,.07,.94));val(gallery,'--gallery-exit',smooth(segment(p,.88,1)));}));
 }
 function paint(){frame=0;const y=window.scrollY;beats.forEach(b=>b.apply(clamp((y-b.start)/(b.end-b.start))));}
 function requestPaint(){if(!frame)frame=requestAnimationFrame(paint);}
 function startMotion(){unbind();unbind=()=>{};resetMotion();if(paused||reduced.matches){syncVideos();return;}root.classList.add('motion-on');measure();if(binder){unbind=binder(beats,measure);}else{const refresh=()=>{measure();requestPaint();};window.addEventListener('scroll',requestPaint,{passive:true});window.addEventListener('resize',refresh,{passive:true});window.addEventListener('orientationchange',refresh);unbind=()=>{window.removeEventListener('scroll',requestPaint);window.removeEventListener('resize',refresh);window.removeEventListener('orientationchange',refresh);if(frame)cancelAnimationFrame(frame);frame=0;};paint();}syncVideos();}
 toggles.forEach(b=>on(b,'click',()=>{paused=!paused;updateToggles();startMotion();syncVideos();}));
 const prefChange=()=>{paused=reduced.matches;updateToggles();startMotion();};on(reduced,'change',prefChange);on(wide,'change',()=>startMotion());
 updateToggles();startMotion();document.fonts.ready.then(()=>{if(!destroyed)startMotion();});
 return()=>{stackObserver.disconnect();stackPanels.forEach(e=>e.style.removeProperty('--stack-panel-height'));destroyed=true;menuExpanded=false;settleMenu();menu.setAttribute('aria-expanded','false');root.classList.remove('menu-motion-disabled');unbind();observer.disconnect();textObserver.disconnect();photoObserver.disconnect();stopPhotos();stopAir();videoType.classList.remove('type-mask-ready');stopText();textRestorers.reverse().forEach(fn=>fn());cleanup.forEach(fn=>fn());videos.forEach(v=>v.pause());resetMotion();};
}
