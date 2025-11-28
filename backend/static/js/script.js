//s This is my Hospital Management System project. It contains basic code to demonstrate a simple UI and functionality.
// this is thr Authservice for managing authentcation and API requestss
class AuthService {
    static getToken() {
        return localStorage.getItem('token');
    }
// this is to settings the tokens
    static setToken(token) {
        localStorage.setItem('token', token);
    }
// this is to getings the users details
    static getUser() {
        const user = localStorage.getItem('user');
        return user ? JSON.parse(user) : null;
    }

    static setUser(user) {
        localStorage.setItem('user', JSON.stringify(user));
    }
// this is to loggings out a users
    static logout() {
        localStorage.removeItem('token');
        localStorage.removeItem('user');
        window.location.href = '/login';
    }
// this is to makings a api's requests
    static async makeRequest(url, options = {}) {
        const token = this.getToken();
        const headers = {
            'Content-Type': 'application/json',
            ...options.headers
        };
// this is to authorizatings a tokens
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
// this is to logins a users
// Puts all the calls to the backends api's in one places.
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
// this is for registers a users
// Saves us from repeatings the same codes in every components.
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

// this is to Globals auths services instances
// Manageings the logins states for the whole apps pretty much.
const authService = AuthService;

// this is to Utility's functions
function formatDate(dateString) {
    return new Date(dateString).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    });
}
// this is to formats dates and timeings
// Has somes quicks links to others parts of the aplication.
function formatDateTime(dateString) {
    return new Date(dateString).toLocaleString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

// this is tfor Checks authentcations on a pages loadings
document.addEventListener('DOMContentLoaded', function() {
    const currentUser = authService.getUser();
    const currentPath = window.location.pathname;

    //  if any users is logged in and trys to acess auths , it redirects to dashboards
    if (currentUser && (currentPath === '/login' || currentPath === '/register')) {
        window.location.href = `/${currentUser.role}/dashboard`;
    }

    // If any  users is not logged in and trys to acess protect pages, thn redirect to login
    if (!currentUser && !['/login', '/register', '/'].includes(currentPath)) {
        window.location.href = '/login';
    }

    // If somes users is logged in and on is homes pages, thn redirects to dashboards
    if (currentUser && currentPath === '/') {
        window.location.href = `/${currentUser.role}/dashboard`;
    }
});

// this is to Globals logouts functions
// Provides the functions for loggings in and out global.
function logout() {
    if (confirm('Are you sure you want to logout?')) {
        authService.logout();
    }
}
// Lets any components checks if the users is loggeds in or not.
// thia is for Show loading spinner
function showLoading() {
    // this is for Implements loadings spinners if it id needed
}

// this is for Hideing loading spinners
function hideLoading() {
    // this is for Implements hideing loadings spinners if it'd needed
}