function toggleEdit(taskId) {
  const display = document.getElementById('task-display-' + taskId);
  const editForm = document.getElementById('task-edit-form-' + taskId);
  const actions = document.getElementById('task-actions-' + taskId);

  display.classList.add('hidden');
  actions.classList.add('hidden');
  editForm.classList.remove('hidden');
  editForm.classList.add('flex');
  editForm.querySelector('input[name="title"]').focus();
}

function cancelEdit(taskId) {
  const display = document.getElementById('task-display-' + taskId);
  const editForm = document.getElementById('task-edit-form-' + taskId);
  const actions = document.getElementById('task-actions-' + taskId);

  editForm.classList.add('hidden');
  editForm.classList.remove('flex');
  display.classList.remove('hidden');
  actions.classList.remove('hidden');
}
