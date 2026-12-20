import test from 'node:test';
import assert from 'node:assert/strict';
import {natMatches, partitionQuestions, fullMock} from '../src/examIntegrity.js';
test('NAT exact and inclusive bounds; rejects malformed inputs',()=>{
 assert.equal(natMatches('2abc','2'),false);
 assert.equal(natMatches('2.01','2'),false);
 assert.equal(natMatches('-2','-2 to -1'),true);
 assert.equal(natMatches('3','1:2;3:4'),true);
 assert.equal(natMatches('2.0001','1:2'),false);
});
test('quarantine known invalid records and normalize subjects',()=>{
 const q={id:'a',year:2020,qn:1,subject:'General_Aptitude',marks:1,type:'NAT',answer:'2',text:'Calculate'};
 const result=partitionQuestions([q,{...q,id:'b',year:2009,qn:61},{...q,id:'c',answer:'Refer to official card'},{...q,id:'d',year:2017,session:'S1'}]);
 assert.equal(result.active.length,1);
 assert.equal(result.active[0].subject,'General Aptitude');
 assert.equal(result.quarantine.length,3);
});
test('mock exact marks and quotas; insufficient pool fails closed',()=>{
 const pool=['General Aptitude','Engineering Mathematics','Network Theory'].flatMap(subject=>[1,2].flatMap(marks=>Array.from({length:40},(_,i)=>({id:subject+marks+i,subject,marks}))));
 const q=fullMock(pool);
 assert.equal(q.length,65);
 assert.equal(new Set(q.map(x=>x.id)).size,65);
 assert.equal(q.reduce((s,x)=>s+x.marks,0),100);
 assert.equal(q.filter(x=>x.subject==='General Aptitude').reduce((s,x)=>s+x.marks,0),15);
 assert.equal(q.filter(x=>x.subject==='Engineering Mathematics').reduce((s,x)=>s+x.marks,0),13);
 assert.equal(fullMock([]),null);
});
