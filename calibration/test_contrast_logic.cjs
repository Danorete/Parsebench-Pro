// Dependency-free check of the production script's state and selection logic.
// The minimal DOM stub is not a real browser; run test_contrast_browser.py too.
const assert = require('node:assert/strict')
const fs = require('node:fs')
const vm = require('node:vm')
const html = fs.readFileSync(__dirname+'/sales-contrasts.html','utf8')
const suite = html.match(/<script type="application\/json" id="suite">([\s\S]*?)<\/script>/)[1]
const script = html.match(/<script>([\s\S]*?)<\/script>/)[1]
class Element {
 constructor(text=''){this.textContent=text;this.children=[];this.options=[];this.value=''}
 add(o){this.options.push(o)}
 append(...nodes){this.children.push(...nodes)}
 replaceChildren(...nodes){this.children=nodes}
 setAttribute(){}
 focus(){}
 contains(){return true}
 querySelectorAll(){return []}
 querySelector(){return null}
}
const nodes = new Map()
const get = id => {
 if(!nodes.has(id))nodes.set(id,new Element())
 return nodes.get(id)
}
get('suite').textContent=suite
get('source').options=['','Wording','Implied meaning','Missing evidence','Review criteria','Other or unsure'].map(value=>({value}))
let saved, selected
const context=vm.createContext({
 document:{
  getElementById:get,
  createElement:()=>new Element(),
  createTextNode:text=>new Element(text),
  createRange:()=>({selectNodeContents(){},setEnd(_,n){this.end=n},toString(){return selected.original.slice(0,this.end)}})
 },
 Option:class{constructor(label,value){this.label=label;this.value=value}},
 localStorage:{getItem:()=>saved??null,setItem:(_,value)=>{saved=value}},
 getSelection:()=>({isCollapsed:false,rangeCount:1,anchorNode:{},focusNode:{},
  getRangeAt:()=>({startContainer:{},startOffset:selected.start,toString:()=>selected.original.slice(selected.start,selected.end)}),
  removeAllRanges(){}}),
 window:{scrollTo(){}},
 confirm:()=>true
})
vm.runInContext(script,context)
const run=code=>vm.runInContext(code,context)
const value=code=>JSON.parse(run('JSON.stringify('+code+')'))
const original=JSON.parse(suite).items[0][1]
const select=(start,end)=>{selected={original,start,end};run('capture()')}
select(0,5);select(13,18);select(20,27)
assert.equal(value('current().spans.length'),3)
select(0,5);assert.match(get('highlight-status').textContent,/already highlighted/)
select(3,9);assert.match(get('highlight-status').textContent,/cannot overlap/)
assert.equal(value('current().spans.length'),3)
run("current().spans[1].category='uncertainty';current().spans[1].note='Reason';persist()")
get('label').value='unclear';get('source').value='Wording';get('note').value='Whole statement'
run('record()')
const full=JSON.parse(saved)
assert.equal(full.annotation_version,2)
assert.equal(full.answers[0].label,'unclear')
assert.equal(full.answers[0].spans[1].text,original.slice(13,18))
assert.equal(full.answers[0].spans[1].note,'Reason')
assert.deepEqual(value('normalize(state)'),full)
get('highlights').children[0].children[0].children[1].onclick()
assert.equal(value('current().spans.length'),2)
assert.equal(value('current().spans[0].note'),'Reason')
get('clear').onclick()
assert.equal(value('current().spans.length'),0)
assert.equal(value('current().label'),'unclear')
assert.equal(value('current().note'),'Whole statement')
const legacy=JSON.parse(JSON.stringify(full))
delete legacy.annotation_version
for(const a of legacy.answers){
 const first=a.spans.shift()
 a.span=first?{start:first.start,end:first.end,text:first.text}:null
 delete a.spans
}
context.legacy=legacy
let migrated=value('normalize(legacy)')
assert.equal(migrated.answers[0].spans[0].text,'Fewer')
assert.equal(migrated.answers[0].label,'unclear')
assert.equal(migrated.answers[0].source,'Wording')
assert.equal(migrated.answers[0].spans[0].note,'')
context.bad=JSON.parse(JSON.stringify(full))
context.bad.answers[0].spans[1].text='incorrect'
assert.throws(()=>run('normalize(bad)'),/Invalid highlight/)
context.bad=JSON.parse(JSON.stringify(full))
context.bad.answers[0].spans.push({start:3,end:8,text:original.slice(3,8)})
assert.throws(()=>run('normalize(bad)'),/Overlapping/)
context.bad=JSON.parse(JSON.stringify(full))
delete context.bad.annotation_version
assert.throws(()=>run('normalize(bad)'),/format version/)
assert.equal(value('current().spans.length'),0)
console.log('Offline regression: multi-span capture, overlap, duplicate, per-span metadata, removal, clear, legacy migration and invalid import validation passed')
