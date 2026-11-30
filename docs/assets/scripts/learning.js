document.querySelectorAll('[data-copy]').forEach(button => {
  button.addEventListener('click', async () => {
    const source = document.getElementById(button.dataset.copy);
    try {
      await navigator.clipboard.writeText(source.textContent);
      button.textContent = '복사했습니다';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(source);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      button.textContent = '선택한 문장을 복사하세요';
    }
  });
});
const search = document.querySelector('#search');
search?.addEventListener('input', () => {
  const term = search.value.trim().toLowerCase();
  let hits = 0;
  document.querySelectorAll('.catalog li').forEach(row => {
    row.hidden = !row.textContent.toLowerCase().includes(term);
    if (!row.hidden) hits++;
  });
  document.querySelector('#hits').textContent = hits + '개 교재';
});
let opened = [];
window.addEventListener('beforeprint', () => {
  opened = [...document.querySelectorAll('details:not([open])')];
  opened.forEach(d => d.open = true);
});
window.addEventListener('afterprint', () => opened.forEach(d => d.open = false));
