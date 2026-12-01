for (const lab of document.querySelectorAll('.matrix')) {
  const [row, column] = lab.querySelectorAll('select');
  const cells = lab.previousElementSibling.querySelectorAll('rect');
  function update() {
    const i = row.selectedIndex;
    const j = column.selectedIndex;
    const value = lab.querySelector('tbody').rows[i].cells[j + 1].textContent;
    lab.querySelector('output').textContent = row.value + ' · ' + column.value + ' → ' + value;
    cells.forEach((cell, index) => {
      cell.setAttribute('stroke-width', index === i * column.length + j ? '3' : '1');
    });
  }
  lab.addEventListener('change', update);
  update();
}
