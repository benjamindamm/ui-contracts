/** A graph owns its renderer/path caches. Imported FIG IDs are not globally unique.
 * OpenPencil 0.16.0's headless singleton clears pictures but retains ID-keyed path
 * caches across unrelated graphs, so sequential file renders can reuse old shapes.
 */
import {SkiaRenderer} from './node_modules/@open-pencil/core/dist/canvas/renderer.js';
import {initCanvasKit} from './node_modules/@open-pencil/core/dist/io/formats/raster/headless.js';
import {renderNodesToImage} from './node_modules/@open-pencil/core/dist/io/formats/raster/render.js';
export async function renderIsolated(graph,pageId,nodeIds,options={}){
 const ck=await initCanvasKit();const surface=ck.MakeSurface(1,1);
 if(!surface)throw new Error('Renderer initialization failed');
 const renderer=new SkiaRenderer(ck,surface);renderer.viewportWidth=1;renderer.viewportHeight=1;renderer.dpr=1;
 try{await renderer.loadFonts();await renderer.prepareForExport(graph,pageId,nodeIds);const bytes=renderNodesToImage(ck,renderer,graph,pageId,nodeIds,{scale:options.scale??1,format:options.format??'PNG',trimTransparent:options.trimTransparent??false});if(!bytes)throw new Error('Raster render failed');return bytes;}
 finally{renderer.destroy();}
}
