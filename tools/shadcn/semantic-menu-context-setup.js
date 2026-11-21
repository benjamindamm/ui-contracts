/* Read a real pointer target; invoke BrowserOS act(click_at, button:right) at this returned point. */
(async()=>{
 const p=await browser.open('http://localhost:5175/?family=context-menu');
 for(const name of ['Dark theme','Right to left']){const s=await p.snapshot();await p.click(s.refs.find(x=>x.name===name).ref);}
 const box=(await p.evaluateInPage(()=>document.querySelector('[data-slot="context-menu-trigger"]').getBoundingClientRect().toJSON())).value;
 return{page:p.id,url:'http://localhost:5175/?family=context-menu',box,action:{kind:'click_at',button:'right',x:box.x+box.width/3,y:box.y+box.height/2}};
})()
