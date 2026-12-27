// Initialization
let rooms = JSON.parse(localStorage.getItem('rp_rooms')) || [];
let bookings = JSON.parse(localStorage.getItem('rp_bookings')) || [];

// Login Handler
document.getElementById('login-form').addEventListener('submit', (e) => {
    e.preventDefault();
    const u = document.getElementById('username').value;
    const p = document.getElementById('password').value;
    if(u === 'admin' && p === '1234') {
        document.getElementById('login-page').classList.add('hidden');
        document.getElementById('main-app').classList.remove('hidden');
        updateDashboard();
    } else {
        document.getElementById('login-error').innerText = "Access Denied: Invalid Credentials";
    }
});

// Navigation System
document.querySelectorAll('.nav-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        
        const target = btn.getAttribute('data-target');
        document.querySelectorAll('.app-section').forEach(s => s.classList.add('hidden'));
        document.getElementById(target).classList.remove('hidden');
        
        // Data Refreshing
        if(target === 'rooms-section') renderRooms();
        if(target === 'bookings-section') prepareBookingDropdown();
        if(target === 'records-section') renderRecords();
        updateDashboard();
    });
});

// AI Agent Brain
function askRoyalAI() {
    const query = document.getElementById('ai-query').value.toLowerCase();
    const chat = document.getElementById('ai-chat-box');
    let reply = "";

    if (query.includes("revenue") || query.includes("money") || query.includes("earn")) {
        const total = bookings.reduce((sum, b) => sum + parseFloat(b.bill), 0);
        reply = `The Royal Treasury has accumulated ₹${total.toLocaleString('en-IN')}.`;
    } else if (query.includes("available") || query.includes("free") || query.includes("vacant")) {
        const count = rooms.filter(r => r.status === 'Available').length;
        reply = `There are currently ${count} suites ready for occupancy.`;
    } else if (query.includes("guest") || query.includes("occupancy")) {
        reply = `We are currently hosting ${bookings.length} guests in the Palace.`;
    } else {
        reply = "My apologies, Sabnam. I can only provide data on revenue, room vacancy, and guest counts at this time.";
    }

    chat.innerHTML += `<p class="user-msg">Sabnam: ${document.getElementById('ai-query').value}</p>`;
    chat.innerHTML += `<p class="ai-msg">Concierge: ${reply}</p>`;
    document.getElementById('ai-query').value = "";
    chat.scrollTop = chat.scrollHeight;
}

// Dashboard Update
function updateDashboard() {
    const today = new Date().toISOString().split('T')[0];
    const dayBookings = bookings.filter(b => b.checkIn === today).length;
    const revenue = bookings.reduce((sum, b) => sum + parseFloat(b.bill), 0);

    document.getElementById('stat-day').innerText = dayBookings;
    document.getElementById('stat-month').innerText = bookings.length;
    document.getElementById('stat-revenue').innerText = "₹" + revenue.toLocaleString('en-IN');
    document.getElementById('stat-rooms').innerText = rooms.length;
    document.getElementById('stat-avail').innerText = rooms.filter(r => r.status === 'Available').length;
    document.getElementById('stat-booked').innerText = rooms.filter(r => r.status === 'Booked').length;
}

// Room Logic
function addRoom() {
    const r = {
        num: document.getElementById('r-num').value,
        type: document.getElementById('r-type').value,
        price: document.getElementById('r-price').value,
        status: 'Available'
    };
    if(!r.num || !r.price) return alert("Fill all details");
    rooms.push(r);
    localStorage.setItem('rp_rooms', JSON.stringify(rooms));
    toggleModal('room-modal');
    renderRooms();
}

function renderRooms() {
    document.getElementById('room-list').innerHTML = rooms.map((r, i) => `
        <tr>
            <td>${r.num}</td>
            <td>${r.type}</td>
            <td>₹${parseFloat(r.price).toLocaleString('en-IN')}</td>
            <td style="color:${r.status === 'Available' ? '#00ff88' : '#ff4d6d'}">${r.status}</td>
            <td><button onclick="deleteRoom(${i})" style="color:red; background:none; border:none; cursor:pointer;">Delete</button></td>
        </tr>
    `).join('');
}

function deleteRoom(i) {
    rooms.splice(i, 1);
    localStorage.setItem('rp_rooms', JSON.stringify(rooms));
    renderRooms();
}

// Booking Logic
function prepareBookingDropdown() {
    const drop = document.getElementById('room-dropdown');
    const avail = rooms.filter(r => r.status === 'Available');
    drop.innerHTML = avail.length ? avail.map(r => `<option value="${r.num}">${r.num} - ${r.type} (₹${r.price})</option>`).join('') : '<option disabled>No Suites Available</option>';
}

document.getElementById('booking-form').addEventListener('submit', (e) => {
    e.preventDefault();
    const rNum = document.getElementById('room-dropdown').value;
    const room = rooms.find(r => r.num === rNum);
    const cin = new Date(document.getElementById('check-in').value);
    const cout = new Date(document.getElementById('check-out').value);
    const days = Math.ceil((cout - cin) / (1000*60*60*24));

    if(days <= 0) return alert("Invalid stay duration!");

    const billAmount = (room.price * days * 1.18).toFixed(2);
    bookings.push({
        guest: document.getElementById('g-name').value,
        room: rNum,
        checkIn: document.getElementById('check-in').value,
        stay: days + " Nights",
        bill: billAmount
    });

    room.status = 'Booked';
    localStorage.setItem('rp_rooms', JSON.stringify(rooms));
    localStorage.setItem('rp_bookings', JSON.stringify(bookings));
    alert(`Reservation Confirmed for ₹${parseFloat(billAmount).toLocaleString('en-IN')}`);
    e.target.reset();
});

// Billing Access
function renderRecords() {
    document.getElementById('record-list').innerHTML = bookings.map((b, i) => `
        <tr>
            <td>${b.guest}</td>
            <td>${b.room}</td>
            <td>${b.stay}</td>
            <td>₹${parseFloat(b.bill).toLocaleString('en-IN')}</td>
            <td><button class="btn-primary" style="padding:5px 15px; font-size:0.7rem;" onclick="generateInvoice(${i})">VIEW BILL</button></td>
        </tr>
    `).join('');
}

function generateInvoice(index) {
    const b = bookings[index];
    const body = document.getElementById('invoice-body');
    body.innerHTML = `
        <div style="margin: 20px 0; font-size: 1.1rem; line-height: 2;">
            <p><strong>GUEST NAME:</strong> ${b.guest.toUpperCase()}</p>
            <p><strong>SUITE NUMBER:</strong> ${b.room}</p>
            <p><strong>STAY DURATION:</strong> ${b.stay}</p>
            <p><strong>CHECK-IN DATE:</strong> ${b.checkIn}</p>
        </div>
        <div style="text-align: right; margin-top: 30px; border-top: 2px solid #000; padding-top: 15px;">
            <h2 style="font-size: 2rem;">TOTAL: ₹${parseFloat(b.bill).toLocaleString('en-IN')}</h2>
            <p>Includes 18% Royal GST</p>
        </div>
    `;
    toggleModal('invoice-modal');
}

// Utilities
function toggleModal(id) { document.getElementById(id).classList.toggle('hidden'); }
setInterval(() => {
    const d = new Date();
    document.getElementById('live-clock').innerText = d.toLocaleTimeString();
    document.getElementById('live-date').innerText = d.toDateString();
}, 1000);

document.getElementById('logout-btn').addEventListener('click', () => location.reload());