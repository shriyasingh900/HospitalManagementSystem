//s This is my Hospital Management System project. It contains basic code to demonstrate a simple UI and functionality.
// this is thr Authservice for managing authentcation and API requestss
class AuthService {
    static getToken() {
        return localStorage.getItem('token');
    }
// this is to setting the token
    static setToken(token) {
        localStorage.setItem('token', token);
    }
// this is to geting the user detail
    static getUser() {
        const user = localStorage.getItem('user');
        return user ? JSON.parse(user) : null;
    }

    static setUser(user) {
        localStorage.setItem('user', JSON.stringify(user));
    }
// this is to logging out a user
    static logout() {
        localStorage.removeItem('token');
        localStorage.removeItem('user');
        window.location.href = '/login';
    }
// this is to making a api request
    static async makeRequest(url, options = {}) {
        const token = this.getToken();
        const headers = {
            'Content-Type': 'application/json',
            ...options.headers
        };
// this is to authorizating a token
        if (token) {
            headers['Authorization'] = `Bearer ${token}`;
        }

        try {
            const response = await fetch(`/api${url}`, {
                ...options,
                headers
            });

            if (response.status === 401) {
                this.logout();
                return null;
            }

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error('API request failed:', error);
            return null;
        }
    }
// this is to login a user
// Puts all the calls to the backend api in one place.
    static async login(email, password) {
        try {
            const response = await this.makeRequest('/auth/login', {
                method: 'POST',
                body: JSON.stringify({ email, password })
            });

            if (response && response.access_token) {
                this.setToken(response.access_token);
                this.setUser(response.user);
                return response.user;
            }
            return null;
        } catch (error) {
            console.error('Login failed:', error);
            return null;
        }
    }
// this is for register a user
// Saves us from repeating the same code in every component.
    static async register(userData) {
        try {
            const response = await this.makeRequest('/auth/register', {
                method: 'POST',
                body: JSON.stringify(userData)
            });

            if (response && response.access_token) {
                this.setToken(response.access_token);
                this.setUser(response.user);
                return response.user;
            }
            return null;
        } catch (error) {
            console.error('Registration failed:', error);
            return null;
        }
    }
}

// this is to Global auth service instances
// Manages the login state for the whole app pretty much.
const authService = AuthService;

// this is to Utility function
function formatDate(dateString) {
    return new Date(dateString).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    });
}
// this is to format date and timeings
// Has some quick links to other parts of the application.
function formatDateTime(dateString) {
    return new Date(dateString).toLocaleString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

// this is tfor Check authentcation on a page loading
document.addEventListener('DOMContentLoaded', function() {
    const currentUser = authService.getUser();
    const currentPath = window.location.pathname;

    //  if any user is logged in and try to access auth , it redirect to dashboard
    if (currentUser && (currentPath === '/login' || currentPath === '/register')) {
        window.location.href = `/${currentUser.role}/dashboard`;
    }

    // If any  user is not logged in and trys to acess protect pages, thn redirect to login
    if (!currentUser && !['/login', '/register', '/'].includes(currentPath)) {
        window.location.href = '/login';
    }

    // If some user is logged in and on is home page, thn redirect to dashboard
    if (currentUser && currentPath === '/') {
        window.location.href = `/${currentUser.role}/dashboard`;
    }
});

// this is to Global logout function
// Provides the functions for logging in and out globally.
function logout() {
    if (confirm('Are you sure you want to logout?')) {
        authService.logout();
    }
}
// Lets any component check if the user is logged in or not.
// thia is for Show loading spinner
function showLoading() {
    // this is for Implement loading spinner if it id needed
}

// this is for Hide loading spinners
function hideLoading() {
    // this is for Implement hideing loading spinners if it'd needed
}