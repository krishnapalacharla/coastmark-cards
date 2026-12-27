'use strict';
const $=id=>document.getElementById(id);
const address='Coastmark Packaging / Chandana Enterprises, Plot No. 13, APIIC MSME Park, Gurrampalem, Visakhapatnam, Andhra Pradesh 531173, India.';
let toastTimer;
function toast(message){$('toast').textContent=message;$('toast').hidden=false;clearTimeout(toastTimer);toastTimer=setTimeout(()=>$('toast').hidden=true,3000);}
async function copyText(text){if(navigator.clipboard&&window.isSecureContext){try{await navigator.clipboard.writeText(text);return true;}catch{}}
 const t=document.createElement('textarea');t.value=text;t.setAttribute('readonly','');t.style.position='fixed';t.style.top='-9999px';document.body.append(t);t.select();let ok=false;try{ok=document.execCommand('copy');}catch{}t.remove();return ok;
}
$('copy-address').addEventListener('click',async()=>toast(await copyText(address)?'Address copied.':'Could not copy. Please select the address to copy it.'));
function closeShare(){$('share-overlay').hidden=true;document.body.style.overflow='';$('share-card').focus();}
$('share-card').addEventListener('click',()=>{$('share-overlay').hidden=false;$('share-message').hidden=true;document.body.style.overflow='hidden';const local=location.protocol==='file:';if(local){$('share-url').value='';$('share-url').placeholder='Available after publishing';$('copy-link').disabled=true;$('share-message').textContent='Open the published contact page to copy its permanent link.';$('share-message').hidden=false;}else{const url=new URL(location.href);url.search='';url.hash='';$('share-url').value=url.href;$('copy-link').disabled=false;}$('share-dialog').focus();});
$('close-share').addEventListener('click',closeShare);$('share-overlay').addEventListener('click',e=>{if(e.target===$('share-overlay'))closeShare();});
$('copy-link').addEventListener('click',async()=>{const ok=await copyText($('share-url').value);if(ok){toast('Contact-card link copied.');closeShare();}else{$('share-url').focus();$('share-url').select();$('share-message').textContent='Select and copy the link above.';$('share-message').hidden=false;}});
document.addEventListener('keydown',e=>{if($('share-overlay').hidden)return;if(e.key==='Escape'){closeShare();return;}if(e.key==='Tab'){const fields=[...$('share-dialog').querySelectorAll('button:not(:disabled),input')],first=fields[0],last=fields.at(-1);if(e.shiftKey&&(document.activeElement===first||document.activeElement===$('share-dialog'))){e.preventDefault();last.focus();}else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus();}}});
