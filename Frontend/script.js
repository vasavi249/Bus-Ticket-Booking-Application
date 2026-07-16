const API_URL = 'http://127.0.0.1:8000';

async function fetchAPI(endpoint, method = 'GET', body = null) {
    const options = {
        method,
        headers: {
            'Content-Type': 'application/json'
        }
    };
    if (body) {
        options.body = JSON.stringify(body);
    }
    
    try {
        const response = await fetch(`${API_URL}${endpoint}`, options);
        if (!response.ok) {
            throw new Error(`Error: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.error('Fetch error:', error);
        throw error;
    }
}

// Utility to handle form submissions
function handleFormSubmit(formId, callback) {
    const form = document.getElementById(formId);
    if (form) {
        form.addEventListener('submit', (e) => {
            e.preventDefault();
            const formData = new FormData(form);
            const data = Object.fromEntries(formData.entries());
            callback(data);
        });
    }
}

// Ensure user is logged in for protected pages
function checkAuth() {
    const user = localStorage.getItem('user');
    if (!user) {
        window.location.href = 'login.html';
    }
    return JSON.parse(user);
}

document.addEventListener('DOMContentLoaded', () => {
    
    // Register
    handleFormSubmit('registerForm', async (data) => {
        try {
            await fetchAPI('/passengers/add/', 'POST', data);
            alert('Registration successful! Please login.');
            window.location.href = 'login.html';
        } catch (e) {
            alert('Registration failed.');
        }
    });

    // Login
    handleFormSubmit('loginForm', async (data) => {
        try {
            const res = await fetchAPI('/passengers/login/', 'POST', data);
            if(res.id) {
                localStorage.setItem('user', JSON.stringify(res));
                window.location.href = 'passenger_dashboard.html';
            } else {
                alert('Invalid credentials');
            }
        } catch (e) {
            alert('Login failed. Please check your credentials.');
        }
    });

    // Handle logout link
    const logoutBtn = document.getElementById('logoutBtn');
    if (logoutBtn) {
        logoutBtn.addEventListener('click', () => {
            localStorage.removeItem('user');
            window.location.href = 'index.html';
        });
    }
});
