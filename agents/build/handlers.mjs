// Run only the reviewed first-party demo. Node vm is not a sandbox for arbitrary code.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';

const html = readFileSync(new URL('./index.html', import.meta.url), 'utf8');
const script = html.split('<script>')[1].split('</script>')[0];
function exercise(code) {
  const rows = [];
  const widgets = {'#roster': {children: rows, append: row => rows.push(row)},
                   '#reset': {}, '[role=status]': {}};
  const document = {
    querySelector: key => widgets[key],
    createElement() {
      const controls = {'.less': {}, '.more': {}, output: {}};
      return {querySelector: key => controls[key]};
    }
  };
  runInNewContext(code, {document}, {timeout:1000});
  assert.equal(rows.length, 2);
  function verify(a, b) {
    assert.equal(widgets['[role=status]'].textContent, (a+b)+' of 5 spots filled');
    [a,b].forEach((n,i)=>{
      const max = [3,2][i];
      const get = rows[i].querySelector;
      assert.equal(get('output').value, n+' / '+max);
      assert.equal(get('.more').disabled, n === max);
      assert.equal(get('.less').disabled, n === 0);
    });
  }
  verify(0,0);
  for(let i=1;i<=3;i++){ rows[0].querySelector('.more').onclick(); verify(i,0); }
  for(let i=1;i<=2;i++){ rows[1].querySelector('.more').onclick(); verify(3,i); }
  rows[0].querySelector('.less').onclick();
  verify(2,2);
  widgets['#reset'].onclick();
  assert.equal(widgets['[role=status]'].textContent, '0 of 5 spots filled', 'Reset regression');
  verify(0,0);
}
exercise(script);
console.log(JSON.stringify({action:'handler_pass',states:8,host:process.version}));
assert.throws(()=>exercise(script.replace('counts.fill(0)','counts.fill(1)')), /Reset regression/);
console.log(JSON.stringify({action:'negative_control',detected:'Reset regression'}));
