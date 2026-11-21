/* Real permissions-policy denial; no mocking navigator.clipboard or events. */
(async()=>{
 const page=await browser.open('http://localhost:5175/?denyClipboard=1');
 const snapshot=await page.snapshot(),button=snapshot.refs.find(x=>x.name==='Copy'&&x.role==='button');
 if(!button)throw new Error('Actual framed Copy control missing');
 await page.focus(button.ref);await page.press('Enter');
 const actual=(await page.evaluateInPage(()=>{const frame=document.querySelector('iframe'),doc=frame.contentDocument,copy=doc.querySelector('[data-slot="code-block-copy-button"]');return{allow:frame.allow,policy:doc.featurePolicy.allowsFeature('clipboard-write'),count:doc.querySelector('[aria-label="Copy click transactions"]').textContent,label:copy.getAttribute('aria-label'),copied:copy.hasAttribute('data-copied'),live:doc.querySelector('[data-slot="code-block-actions"] [aria-live]').textContent,active:doc.activeElement===copy,fallback:doc.querySelector('#code-help').textContent,preTab:doc.querySelector('pre').tabIndex};})).value;
 if(actual.policy!==false||actual.count!=='1'||actual.label!=='Copy'||actual.copied||actual.live!==''||!actual.active||!actual.fallback.includes('copy manually')||actual.preTab!==0)throw new Error('Actual rejection/source fallback mismatch '+JSON.stringify(actual));
 await page.close();return{format:'shadcn-semantic-clipboard-denied/1',result:'PASS',family:'code-block',actual,checks:['Real native Enter reaches caller callback exactly once inside actual denied iframe','Browser permissions policy denies clipboard write; source keeps Copy and empty success live text','Actual focus retained and persistent native selection fallback remains available'],scope:'Bounded actual rejected promise path with supported secure-context Clipboard API; missing API synchronous throws remain a documented source limitation.'};
})()
