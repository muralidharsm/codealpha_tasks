document.querySelectorAll('[maxlength]').forEach(field => {
  if(field.tagName !== 'TEXTAREA') return;
  const counter = document.createElement('small');
  field.after(counter);
  field.addEventListener('input', () => {
    counter.textContent = field.value.length + ' / ' + field.maxLength;
  });
});
const search = document.querySelector('#search');
search?.addEventListener('input', () => {
  const prints = [...document.querySelectorAll('.poster')];
  prints.forEach(p => p.hidden = !p.innerText.toLowerCase().includes(search.value.toLowerCase()));
  document.querySelector('#empty').hidden = prints.some(p => !p.hidden);
});
