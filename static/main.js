async function createTask() {
  const name = document.getElementById('taskName').value;
  await fetch('http://localhost:8000/task', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ name })
  });
  loadTasks();
}

async function loadTasks() {
  const res = await fetch('http://localhost:8000/tasks');
  const tasks = await res.json();
  const ul = document.getElementById('taskList');
  ul.innerHTML = '';
  tasks.forEach(t => {
    const li = document.createElement('li');
    li.textContent = `${t.name} - ${t.status}`;
    ul.appendChild(li);
  });
}

loadTasks();