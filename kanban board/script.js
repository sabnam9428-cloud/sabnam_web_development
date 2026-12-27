let users = JSON.parse(localStorage.getItem('kanbanUsers')) || [];
let tasks = JSON.parse(localStorage.getItem('kanbanTasks')) || [];
let currentUser = localStorage.getItem('kanbanSession') || null;
let currentEditingTaskId = null;
let isLoginMode = true;

const months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];

document.addEventListener('DOMContentLoaded', initApp);

function initApp() {
    const authOverlay = document.getElementById('authOverlay');
    const mainApp = document.getElementById('mainApp');
    const modal = document.getElementById('taskModal');
    
    modal.style.display = 'none';

    if (currentUser) {
        authOverlay.style.display = 'none';
        mainApp.style.display = 'grid';
        document.getElementById('welcomeUserText').innerText = `Hello, ${currentUser}`;
        updateAssigneeDropdown();
        renderTasks();
    } else {
        authOverlay.style.display = 'flex';
        mainApp.style.display = 'none';
    }
}

function handleAuth() {
    const name = document.getElementById('authName').value.trim();
    const pass = document.getElementById('authPass').value.trim();
    if (!name || !pass) return alert("Fields cannot be empty");

    if (isLoginMode) {
        const user = users.find(u => u.name === name && u.pass === pass);
        if (user) {
            localStorage.setItem('kanbanSession', name);
            currentUser = name;
            initApp();
        } else alert("Invalid Login");
    } else {
        if (users.some(u => u.name === name)) return alert("User already exists");
        users.push({ name, pass });
        localStorage.setItem('kanbanUsers', JSON.stringify(users));
        alert("Account Created! You can login now.");
        toggleAuthMode();
    }
}

function toggleAuthMode() {
    isLoginMode = !isLoginMode;
    document.getElementById('authTitle').innerText = isLoginMode ? "Login to Pro-Flow" : "Join the Team";
    document.getElementById('authBtn').innerText = isLoginMode ? "Login" : "Sign Up";
}

function logout() {
    localStorage.removeItem('kanbanSession');
    location.reload();
}

function addTask() {
    const content = document.getElementById('taskInput').value.trim();
    const assignee = document.getElementById('assigneeInput').value.trim();
    if (!content) return;

    tasks.push({
        id: 't-' + Date.now(),
        content: content,
        assignee: assignee || 'Unassigned',
        month: months[new Date().getMonth()],
        status: 'backlog',
        comments: []
    });
    saveAndRender();
    document.getElementById('taskInput').value = '';
    document.getElementById('assigneeInput').value = '';
}

function updateAssigneeDropdown() {
    const sel = document.getElementById('assigneeFilter');
    const unique = [...new Set(tasks.map(t => t.assignee))];
    sel.innerHTML = '<option value="All">Everyone</option>';
    unique.forEach(u => {
        const op = document.createElement('option');
        op.value = u; op.innerText = u;
        sel.appendChild(op);
    });
}

function saveAndRender() {
    localStorage.setItem('kanbanTasks', JSON.stringify(tasks));
    updateAssigneeDropdown();
    renderTasks();
}

function renderTasks() {
    const mF = document.getElementById('monthFilter').value;
    const aF = document.getElementById('assigneeFilter').value;
    document.querySelectorAll('.task-list').forEach(l => l.innerHTML = '');

    tasks.filter(t => (mF==='All' || t.month===mF) && (aF==='All' || t.assignee===aF)).forEach(t => {
        const d = document.createElement('div');
        d.className = 'task'; d.id = t.id; d.draggable = true;
        d.onclick = () => openTaskDetails(t.id);
        d.ondragstart = (e) => e.dataTransfer.setData("text", t.id);
        d.innerHTML = `<button class="delete-btn" onclick="delTask('${t.id}', event)">✕</button>
                       <p>${t.content}</p>
                       <span class="assignee-badge">👤 ${t.assignee}</span>`;
        document.querySelector(`#${t.status} .task-list`).appendChild(d);
    });
}

function delTask(id, e) {
    e.stopPropagation();
    tasks = tasks.filter(t => t.id !== id);
    saveAndRender();
}

// Drag & Drop
function allowDrop(e) { e.preventDefault(); }
function drop(e) {
    e.preventDefault();
    const id = e.dataTransfer.getData("text");
    const col = e.currentTarget.id;
    tasks = tasks.map(t => t.id === id ? {...t, status: col} : t);
    saveAndRender();
}

// Modal Logic
function openTaskDetails(id) {
    currentEditingTaskId = id;
    const t = tasks.find(x => x.id === id);
    document.getElementById('modalTaskTitle').innerText = t.content;
    document.getElementById('modalTaskAssignee').innerText = `Owner: ${t.assignee}`;
    document.getElementById('taskModal').style.display = 'flex';
    renderComments();
}
function closeModal() { document.getElementById('taskModal').style.display = 'none'; }

function addComment() {
    const txt = document.getElementById('commentInput').value.trim();
    if(!txt) return;
    const t = tasks.find(x => x.id === currentEditingTaskId);
    t.comments.push({text: txt, date: new Date().toLocaleTimeString()});
    document.getElementById('commentInput').value = '';
    saveAndRender();
    renderComments();
}

function renderComments() {
    const t = tasks.find(x => x.id === currentEditingTaskId);
    document.getElementById('commentList').innerHTML = t.comments.map(c => 
        `<div class="comment-item">${c.text}<br><small style="color:#ff85a2">${c.date}</small></div>`
    ).join('');
}

window.onclick = (e) => { if(e.target.id === 'taskModal') closeModal(); };