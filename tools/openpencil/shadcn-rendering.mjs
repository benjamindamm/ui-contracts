/** Local-only rendering fonts, shared by native extract and readback preview checks. */
import {readFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {fontManager} from './node_modules/@open-pencil/core/dist/index.js';
export async function loadShadcnRenderFonts(){
 const root=new URL('../../',import.meta.url);
 const entries=[...['Regular','Medium','SemiBold','Bold'].map(style=>({family:'Inter',style,path:`tools/openpencil/node_modules/@open-pencil/core/assets/Inter-${style}.ttf`})),
 {family:'Noto Naskh Arabic',style:'Regular',path:'tools/openpencil/node_modules/@open-pencil/core/assets/NotoNaskhArabic-Regular.ttf'},
 ...['Regular','Medium','SemiBold','Bold'].map(style=>({family:'Geist',style,path:'apps/shadcn-react/node_modules/@fontsource-variable/geist/files/geist-latin-wght-normal.woff2'}))];
 const inputs={};
 for(const {family,style,path} of entries){const bytes=await readFile(new URL(path,root));const sha256=createHash('sha256').update(bytes).digest('hex');fontManager.markLoaded(family,style,Uint8Array.from(bytes).buffer,'local:'+sha256);inputs[path]=sha256;}
 fontManager.setArabicFallbackFamily('Noto Naskh Arabic');
 return inputs;
}
