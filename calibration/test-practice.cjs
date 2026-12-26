const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const source=fs.readFileSync(require('node:path').join(__dirname, 'Parsebench-v2-practice.html'),'utf8').split('<script>')[1].split('</script>')[0]
const inputs={},elements={},memory={};let dl
class Element {
 constructor(){this.children=[];this.value=''}
 append(x){x.parentElement=this;this.children.push(x);if(x.name)inputs[x.name]=x}
 add(){} focus(){} click(){} replaceChildren(){this.children=[]}
}
inputs.reason=new Element()
const context=vm.createContext({document:{getElementById:id=>elements[id]??=new Element(),createElement:()=>new Element()},localStorage:{setItem:(k,v)=>memory[k]=v,getItem:k=>memory[k]},Option:class{},FormData:class{constructor(){return Object.entries(inputs).filter(([k,x])=>!x.disabled).map(([k,x])=>[k,x.value])}},window:{scrollTo(){}},URL:{createObjectURL:x=>dl=x},Blob,setTimeout(){},confirm:()=>true})
elements.form={elements:{namedItem:k=>inputs[k]}}
const run=s=>vm.runInContext(s,context)
run(source)
const submit=()=>elements.form.onsubmit({preventDefault(){}})
inputs.variables.value='U';inputs.check.value='U';elements.form.oninput()
assert.equal(inputs.variables_source.disabled,false)
inputs.variables_source.value='implicit';inputs.variables_detail.value='compare'
inputs.check_source.value='rule';elements.form.oninput()
run('state=read(localStorage.getItem(version));render()')
assert.equal(inputs.variables_detail.value,'compare')
inputs.check.value='Y';elements.form.oninput()
assert(!('check_source' in run('state.answers[0]')))
assert.equal(run('state.answers[0].variables_source'),'implicit')
inputs.variables.value='N';elements.form.oninput()
assert.equal(inputs.variables_detail.value,'')
assert(inputs.variables_source.disabled)
submit();assert.equal(run('state.index'),0)
let batch=['ok YYNNN 0','ok YNYNN 1','likely YNNNN 2','ok YNNNY 0','missing NNYNN 1','ok YNNNN 2','fact YNNNN 1','ok YNYYN 1']
for(let [i,row] of batch.entries()){
 const [e,t,c]=row.split(' ')
 const data=[e,...t,c,'alternatives',i===2?'yes':'no']
 run('names').forEach((k,j)=>inputs[k].value=data[j])
 inputs.reason.value='Evidence '+i;elements.form.oninput()
 if(i===0){elements.save.onclick();assert.equal(run('read(localStorage.getItem(version)).answers[0].reason'),'Evidence 0')}
 submit()
}
assert(run('state.done'));assert.equal(elements.cards.children.length,8)
assert(elements.cards.children.every(a=>a.children[2].textContent==='Your choices match the draft'))
elements.export.onclick()
;(async()=>{let obj=JSON.parse(await dl.text());assert.equal(obj.answers.length,8)
assert.throws(()=>run("read('{}')"));assert.throws(()=>run("read(JSON.stringify({...state,answers:[]}))"))
obj.answers[0].count='unknown';obj.answers[0].limit='U';obj.answers[0].evidence='pending'
await elements.resume.onchange({target:{files:[{text:async()=>JSON.stringify(obj)}]}})
assert.equal(elements.cards.children[0].children[2].textContent,'Worth discussing')
assert.equal(run('state.answers[0].limit'),'U')
console.log('All 8 readings, draft, validation, export, restore and uncertain answers passed in a simulated DOM')})()
