function showToast(message, type='success') {
  const container = document.getElementById('toastContainer');
  if (!container) return;
  const toast = document.createElement('div');
  toast.className = `toast align-items-center text-bg-${type} border-0`;
  toast.role = 'alert';
  toast.innerHTML = `<div class="d-flex"><div class="toast-body">${message}</div><button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button></div>`;
  container.appendChild(toast);
  const bsToast = new bootstrap.Toast(toast);
  bsToast.show();
}

function toggleStatus(select, roomId){
  const status = select.value;
  const card = select.closest('.card');
  card.classList.remove('border-success','border-warning','border-danger');
  if(status==='Occupied'){card.classList.add('border-warning');}
  else if(status==='Maintenance'){card.classList.add('border-danger');}
  else {card.classList.add('border-success');}
  fetch('/rooms/board/update-status/', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]')?.value || '' },
    body: JSON.stringify({ room_id: roomId, status })
  }).then(() => showToast(`Room ${roomId} updated to ${status}`, 'success')).catch(() => showToast('Unable to update room status', 'danger'));
}

document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('reservation-form');
  if (!form) return;
  form.addEventListener('submit', (event) => {
    const checkIn = document.getElementById('check_in_date').value;
    const checkOut = document.getElementById('check_out_date').value;
    if (checkIn && checkOut && checkOut <= checkIn) {
      event.preventDefault();
      showToast('Check-out date must be after the check-in date.', 'danger');
    }
  });
});
