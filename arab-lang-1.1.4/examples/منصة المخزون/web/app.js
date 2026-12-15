'use strict';
async function request(options) {
 const response = await fetch('/api/stock',options); if(!response.ok) throw Error(`HTTP ${response.status}`); return response.json();
}
async function render(){
 const status=document.querySelector('#status');const stock=document.querySelector('#stock');
 try {
  const next=document.createDocumentFragment();
  for(const item of await request()){
   const row=next.appendChild(document.createElement('tr'));
   row.insertCell().textContent=item.name;
   const input=row.insertCell().appendChild(document.createElement('input'));Object.assign(input,{type:'number',min:0,max:100000,value:item.quantity});input.setAttribute('aria-label',`كمية ${item.name}`);
   row.insertCell().textContent=item.reorder;
   const btn=row.insertCell().appendChild(document.createElement('button'));btn.textContent='حفظ';btn.onclick=async()=>{
    try{if(!input.value || !input.checkValidity()) throw Error('أدخل عدداً صالحاً'); await request({method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id:item.id,quantity:Number(input.value)})}); await render();status.textContent='حُفظت الكمية';}
    catch(error){status.textContent=error.message;}
   };
  }
  stock.replaceChildren(next);
 }catch(error){status.textContent=error.message;}
}
render();
