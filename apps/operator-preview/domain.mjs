export const modes = ["hotspot", "userman"];
const alphabets = {number:"0123456789",letters:"ABCDEFGHJKLMNPQRSTUVWXYZ",mixed:"23456789ABCDEFGHJKLMNPQRSTUVWXYZ"};
export function initialState(){
  return {profiles:[{id:"p1",name:"باقة 500 ميجا",mode:"hotspot",price:500,megabytes:500,hours:15,days:7},{id:"p2",name:"باقة 1 جيجا",mode:"userman",price:1000,megabytes:1024,hours:60,days:15}],points:[{id:"s1",name:"المحل الرئيسي"}],cards:[],sales:[]};
}
function integer(n,min,max,label){if(!Number.isSafeInteger(n)||n<min||n>max)throw Error(label);return n;}
function name(s){if(typeof s!=="string"||!s.trim()||s.trim().length>60)throw Error("أدخل اسمًا صحيحًا (1–60 حرفًا)");return s.trim();}
function mode(m){if(!modes.includes(m))throw Error("اختر نوع الإدارة");return m;}
function uid(){return globalThis.crypto.randomUUID();}
export function addProfile(state,input){
  const p={id:uid(),name:name(input.name),mode:mode(input.mode),price:integer(input.price,0,100000000,"السعر غير صالح"),megabytes:integer(input.megabytes,0,100000000,"التحميل غير صالح"),hours:integer(input.hours,0,87600,"الوقت غير صالح"),days:integer(input.days,0,3650,"الصلاحية غير صالحة")};
  if(state.profiles.some(x=>x.mode===p.mode&&x.name===p.name))throw Error("الباقة موجودة بالفعل");
  return {...state,profiles:[...state.profiles,p]};
}
export function addPoint(state,value){const n=name(value);if(state.points.some(p=>p.name===n))throw Error("نقطة البيع موجودة");return {...state,points:[...state.points,{id:uid(),name:n}]};}
function randomText(length,alphabet){
  let result="";const limit=256-(256%alphabet.length);
  while(result.length<length){for(const b of globalThis.crypto.getRandomValues(new Uint8Array(32))){if(b<limit&&result.length<length)result+=alphabet[b%alphabet.length];}}
  return result;
}
export function generate(state,input){
  const m=mode(input.mode),p=state.profiles.find(x=>x.id===input.profileId&&x.mode===m);
  if(!p)throw Error("اختر باقة من النوع الصحيح");
  const count=integer(input.count,1,100,"العدد من 1 إلى 100"),length=integer(input.length,4,20,"طول الجزء العشوائي من 4 إلى 20");
  const alphabet=alphabets[input.format];if(!alphabet)throw Error("اختر صيغة الكرت");
  const prefix=input.prefix??"",suffix=input.suffix??"";
  if(!/^[a-zA-Z0-9]{0,8}$/.test(prefix)||! /^[a-zA-Z0-9]{0,8}$/.test(suffix))throw Error("البادئة والنهاية: حتى 8 أحرف أو أرقام إنجليزية");
  if(!["none","same","separate"].includes(input.passwordMode))throw Error("اختر طريقة كلمة المرور");
  const used=new Set(state.cards.filter(c=>c.mode===m).map(c=>c.username));
  const cards=[];
  for(let i=0;i<count;i++){
    let username;for(let attempt=0;attempt<500;attempt++){const candidate=prefix+randomText(length,alphabet)+suffix;if(!used.has(candidate)){username=candidate;break;}}
    if(!username)throw Error("لا توجد رموز كافية، زد الطول");used.add(username);
    cards.push({id:uid(),username,password:input.passwordMode==="none"?"":input.passwordMode==="same"?username:randomText(length,alphabet),mode:m,profileId:p.id,profileName:p.name,price:p.price,status:"available"});
  }
  return {...state,cards:[...cards,...state.cards]};
}
export function filterCards(state,{mode:m,query="",status="all"}){return state.cards.filter(c=>c.mode===m&&(status==="all"||c.status===status)&&(c.username+" "+c.profileName).toLowerCase().includes(query.trim().toLowerCase()));}
function selected(state,ids){const unique=new Set(ids);const cards=state.cards.filter(c=>unique.has(c.id));if(!cards.length||cards.length!==unique.size)throw Error("حدد كروتًا موجودة");return cards;}
export function changeStatus(state,ids,action){
  const cards=selected(state,ids);if(!["enable","disable","delete"].includes(action))throw Error("إجراء غير معروف");
  if(cards.some(c=>c.status==="sold"))throw Error("لا يمكن تعديل الكروت المباعة");
  const set=new Set(ids);
  return {...state,cards:action==="delete"?state.cards.filter(c=>!set.has(c.id)):state.cards.map(c=>set.has(c.id)?{...c,status:action==="enable"?"available":"disabled"}:c)};
}
export function sell(state,ids,pointId,now=new Date().toISOString()){
  const cards=selected(state,ids),point=state.points.find(p=>p.id===pointId);
  if(!point)throw Error("اختر نقطة البيع");if(cards.some(c=>c.status!=="available"))throw Error("البيع للكروت المتاحة فقط");
  const set=new Set(ids),sale={id:uid(),date:now,point:point.name,count:cards.length,total:cards.reduce((n,c)=>n+c.price,0),items:cards.map(c=>({id:c.id,username:c.username,profileName:c.profileName,mode:c.mode,price:c.price}))};
  return {...state,cards:state.cards.map(c=>set.has(c.id)?{...c,status:"sold"}:c),sales:[sale,...state.sales]};
}
export function totals(state){return {available:state.cards.filter(c=>c.status==="available").length,sold:state.cards.filter(c=>c.status==="sold").length,disabled:state.cards.filter(c=>c.status==="disabled").length,revenue:state.sales.reduce((n,s)=>n+s.total,0)};}
