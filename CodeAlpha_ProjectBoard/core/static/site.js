document.querySelectorAll('[maxlength]').forEach(field => {
  if(field.tagName !== 'TEXTAREA') return;
  const counter = document.createElement('small');
  field.after(counter);
  field.addEventListener('input', () => {
    counter.textContent = field.value.length + ' / ' + field.maxLength;
  });
});
const mine = document.querySelector('#mine');
mine?.addEventListener('click', () => {
  const filter = mine.textContent === 'My tasks';
  document.querySelectorAll('article').forEach(card => {
    card.hidden = filter && card.dataset.person !== mine.dataset.user;
  });
  mine.textContent = filter ? 'Show all' : 'My tasks';
});
