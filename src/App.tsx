import {useLayoutEffect,useRef} from 'react';
import gsap from 'gsap';
import {ScrollTrigger} from 'gsap/ScrollTrigger';
import page from './page.html?raw';
import {attachExperience,type MotionBinder} from './motion-core';
gsap.registerPlugin(ScrollTrigger);
const gsapBinder:MotionBinder=(beats,refresh)=>{
 const mm=gsap.matchMedia();
 mm.add('(prefers-reduced-motion: no-preference)',()=>{
  const timelines=beats.map(beat=>{
   const state={p:0};
   const timeline=gsap.timeline({scrollTrigger:{trigger:beat.node,start:'top top',end:()=>`+=${Math.max(1,beat.node.offsetHeight-(beat.node.classList.contains('hero')?0:(beat.node.firstElementChild as HTMLElement).offsetHeight))}`,scrub:true,invalidateOnRefresh:true}});
   timeline.to(state,{p:1,duration:1,ease:'none',onUpdate:()=>beat.apply(state.p)});return timeline;
  });
  const onRefresh=()=>refresh();ScrollTrigger.addEventListener('refreshInit',onRefresh);
  ScrollTrigger.refresh();return()=>{ScrollTrigger.removeEventListener('refreshInit',onRefresh);timelines.forEach(t=>{t.scrollTrigger?.kill();t.kill();});};
 });return()=>mm.revert();
};
export default function App(){const ref=useRef<HTMLDivElement>(null);useLayoutEffect(()=>ref.current?attachExperience(ref.current,gsapBinder):undefined,[]);return <div ref={ref} dangerouslySetInnerHTML={{__html:page}}/>;}
