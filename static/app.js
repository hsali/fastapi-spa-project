const registerForm = document.getElementById('register-form');
const loginForm = document.getElementById('login-form');
const tokenDiv = document.getElementById('token');
const callHelloBtn = document.getElementById('call-hello');
const helloResult = document.getElementById('hello-result');

let accessToken = null;

registerForm.addEventListener('submit', async (e) => {
  e.preventDefault();
  const form = new FormData(registerForm);
  const data = {};
  form.forEach((v, k) => (data[k] = v));
  const res = await fetch('/register', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
  const body = await res.json();
  alert(res.ok ? `Registered ${body.username}` : `Error: ${body.detail || JSON.stringify(body)}`);
});

loginForm.addEventListener('submit', async (e) => {
  e.preventDefault();
  const form = new FormData(loginForm);
  const data = {};
  form.forEach((v, k) => (data[k] = v));
  const res = await fetch('/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
  const body = await res.json();
  if (res.ok && body.access_token) {
    accessToken = body.access_token;
    tokenDiv.textContent = accessToken;
  } else {
    alert(`Login failed: ${body.detail || JSON.stringify(body)}`);
  }
});

callHelloBtn.addEventListener('click', async () => {
  if (!accessToken) return alert('Login first to get a token');
  const res = await fetch('/hello', {
    headers: { Authorization: 'Bearer ' + accessToken },
  });
  const body = await res.json();
  helloResult.textContent = JSON.stringify(body, null, 2);
});
