document.querySelectorAll('[maxlength]').forEach(field => {
  if(field.tagName !== 'TEXTAREA') return;
  const counter = document.createElement('small');
  field.after(counter);
  field.addEventListener('input', () => {
    counter.textContent = field.value.length + ' / ' + field.maxLength;
  });
});
const find = document.querySelector('#find');
find.addEventListener('input', () => {
  document.querySelectorAll('.person').forEach(person => {
    person.style.display = person.textContent.toLowerCase().includes(find.value.toLowerCase()) ? '' : 'none';
  });
});
