const API_URL = '/api';   

let currentUser = null;   

async function login(username, password) {
    const response = await fetch(`${API_URL}/login`, {   
        method: 'POST',   
        headers: { 'Content-Type': 'application/json' },   
        body: JSON.stringify({ username, password }),   
    });
    const data = await response.json();   
    if (data.token) {   
        currentUser = { username, token: data.token };   
        localStorage.setItem('user', JSON.stringify(currentUser));   
        return true;   
    }
    return false;   
}

async function logout() {
    if (!currentUser) return;   
    await fetch(`${API_URL}/logout`, {   
        method: 'POST',   
        headers: { 'Authorization': `Bearer ${currentUser.token}` },   
    });
    currentUser = null;   
    localStorage.removeItem('user');   
}

async function getPosts() {
    const response = await fetch(`${API_URL}/posts`);   
    return response.json();   
}

async function getPost(id) {
    const response = await fetch(`${API_URL}/posts/${id}`);   
    return response.json();   
}

async function createPost(title, content) {
    if (!currentUser) return null;   
    const response = await fetch(`${API_URL}/posts`, {   
        method: 'POST',   
        headers: {   
            'Content-Type': 'application/json',   
            'Authorization': `Bearer ${currentUser.token}`,   
        },
        body: JSON.stringify({ title, content }),   
    });
    return response.json();   
}

async function deletePost(id) {
    if (!currentUser) return false;   
    const response = await fetch(`${API_URL}/posts/${id}`, {   
        method: 'DELETE',   
        headers: { 'Authorization': `Bearer ${currentUser.token}` },   
    });
    return response.ok;   
}

function renderPosts(posts) {
    const container = document.getElementById('posts');   
    container.innerHTML = '';   
    posts.forEach(post => {   
        const article = document.createElement('article');   
        article.innerHTML = `   
            <h2>${post.title}</h2>   
            <p>${post.content}</p>   
            <small>By ${post.author}</small>   
        `;
        container.appendChild(article);   
    });
}

document.addEventListener('DOMContentLoaded', async () => {
    const saved = localStorage.getItem('user');   
    if (saved) {   
        currentUser = JSON.parse(saved);   
    }
    const posts = await getPosts();   
    renderPosts(posts);   
});
