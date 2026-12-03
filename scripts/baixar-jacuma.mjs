// Fotografia real CC BY-SA 3.0, Gustavolopes175 / Wikimedia Commons.
import { mkdir, stat, writeFile, rename } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
const dir=fileURLToPath(new URL('../public/media/',import.meta.url));
const dest=dir+'jacuma.jpg';
try{if((await stat(dest)).size>10000)process.exit(0);}catch{}
try{
 const response=await fetch('https://upload.wikimedia.org/wikipedia/commons/2/2a/Praia_de_Jacum%C3%A3.jpg',{signal:AbortSignal.timeout(7000),headers:{'User-Agent':'CasaVistaMar360Prototype/1.0 (licensed photo retrieval)'}});
 if(!response.ok)throw new Error('HTTP '+response.status);
 const data=new Uint8Array(await response.arrayBuffer());
 if(data.length<10000||data.length>12_000_000||data[0]!==255||data[1]!==216)throw new Error('Imagem invalida');
 await mkdir(dir,{recursive:true});await writeFile(dest+'.tmp',data);await rename(dest+'.tmp',dest);console.log('Jacuma: fotografia regional salva.');
}catch(e){console.warn('Jacuma: download local indisponivel; a pagina tentara a fonte original pela internet.');}
