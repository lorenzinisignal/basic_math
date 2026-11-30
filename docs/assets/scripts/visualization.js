const lab = document.querySelector('#experiment');
if (lab) {
  const sets = {natural:[0,1,2,3,4], integer:[-3,-2,-1,0,1,2,3], even:[-4,-2,0,2,4], odd:[-3,-1,1,3], finite:[1,3]};
  const symbols = {add:'+',sub:'−',mul:'×',div:'÷'};
  const {domain,left,right,operation} = lab.elements;
  function fillInputs() {
    for (const input of [left,right]) {
      const previous = Number(input.value);
      input.replaceChildren(...sets[domain.value].map(n => new Option(String(n),String(n))));
      if (sets[domain.value].includes(previous)) input.value = String(previous);
    }
  }
  function update() {
    const a = Number(left.value), b = Number(right.value), op = operation.value;
    const expression = a + ' ' + symbols[op] + ' ' + b;
    const out = lab.querySelector('output');
    if (op === 'div' && b === 0) {
      out.textContent = expression + ' · 미정의. 0으로 나눈 몫은 정할 수 없습니다.';
      return;
    }
    const n = {add:a+b,sub:a-b,mul:a*b,div:a/b}[op];
    const inside = {natural:Number.isInteger(n) && n>=0,integer:Number.isInteger(n),even:Number.isInteger(n) && n%2===0,odd:Number.isInteger(n) && n%2!==0,finite:[1,3].includes(n)}[domain.value];
    const value = Number.isInteger(n) ? String(n) : '(' + a + ')/(' + b + ')';
    out.textContent = expression + ' = ' + value + (inside ? ' · 집합 안. 이 쌍은 조건을 만족합니다.' : ' · 집합 밖. 이 쌍이 닫힘의 반례입니다.');
  }
  fillInputs(); left.value='1'; right.value='3';
  lab.addEventListener('change', event => {
    if (event.target === domain) fillInputs();
    update();
  });
  update();
}
