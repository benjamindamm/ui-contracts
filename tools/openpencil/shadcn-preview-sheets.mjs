/** Build local inspection sheets without modifying deliverable images. */
import {readdir,readFile,writeFile,mkdir} from 'node:fs/promises';
import {initCanvasKit} from './node_modules/@open-pencil/core/dist/io/formats/raster/headless.js';
const ck=await initCanvasKit();const root=new URL('../../',import.meta.url);
const base='libraries/shadcn/components/';const slugs=(await readdir(new URL(base,root))).sort();
const out=new URL('.runtime/shadcn-inventory/contact-sheets/',root);await mkdir(out,{recursive:true});
const bytes=await readFile(new URL('tools/openpencil/node_modules/@open-pencil/core/assets/Inter-Regular.ttf',root));
const face=ck.Typeface.MakeFreeTypeFaceFromData(bytes);const font=new ck.Font(face,17);const paint=new ck.Paint();paint.setAntiAlias(true);paint.setColor(ck.BLACK);
for(let start=0;start<slugs.length;start+=18){
 const surface=ck.MakeSurface(1800,2280),canvas=surface.getCanvas();canvas.clear(ck.Color(230,230,230,1));
 for(const [j,slug] of slugs.slice(start,start+18).entries()){
  const png=await readFile(new URL(base+slug+'/preview.png',root));const image=ck.MakeImageFromEncoded(png);const scale=Math.min(286/image.width(),720/image.height());
  const w=image.width()*scale,h=image.height()*scale,x=j%6*300+(300-w)/2,y=Math.floor(j/6)*760+30;
  canvas.drawImageRect(image,ck.XYWHRect(0,0,image.width(),image.height()),ck.XYWHRect(x,y,w,h),paint);
  canvas.drawText(slug,j%6*300+5,Math.floor(j/6)*760+22,paint,font);image.delete();
 }
 const image=surface.makeImageSnapshot();await writeFile(new URL(`batch-${start/18+1}.png`,out),image.encodeToBytes());image.delete();surface.delete();
}
font.delete();face.delete();paint.delete();
