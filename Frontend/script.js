// Global Frontend Configuration
const API_BASE_URL = 'http://127.0.0.1:8000/';

// Toast Notification System
function showToast(message, type = 'success') {
    const container = document.getElementById('toast-container');
    if (!container) return;

    const toast = document.createElement('div');
    toast.className = `toast glass-container ${type}`;
    
    const icon = type === 'success' 
        ? '<i class="fa-solid fa-circle-check" style="font-size: 1.2rem;"></i>' 
        : '<i class="fa-solid fa-triangle-exclamation" style="font-size: 1.2rem;"></i>';

    toast.innerHTML = `
        ${icon}
        <span>${message}</span>
    `;

    container.appendChild(toast);

    // Fade out and remove after 3.5s
    setTimeout(() => {
        toast.style.animation = 'fadeOut 0.5s ease forwards';
        setTimeout(() => toast.remove(), 500);
    }, 3500);
}

// Session Helpers
function getSessionUser() {
    try {
        const u = localStorage.getItem('aura_user');
        return u ? JSON.parse(u) : null;
    } catch (e) {
        console.error("Session parse error:", e);
        return null;
    }
}

function logoutUser() {
    localStorage.removeItem('aura_user');
    showToast("Signed out successfully", "success");
    setTimeout(() => window.location.href = 'index.html', 1000);
}

// Sync Navigation Bar Authentication Status
function updateAuthStatusUI() {
    const container = document.getElementById('auth-status-container');
    if (!container) return;

    const user = getSessionUser();
    if (user) {
        if (user.role === 'admin') {
            container.innerHTML = `
                <div class="user-badge" style="border-color: #e74c3c; color: #e74c3c;">
                    <i class="fa-solid fa-user-shield"></i> Admin
                </div>
                <span class="logout-btn" onclick="logoutUser()">Logout</span>
            `;
        } else {
            container.innerHTML = `
                <div class="user-badge">
                    <i class="fa-solid fa-circle-user"></i> ${user.full_name.split(' ')[0]}
                </div>
                <span class="logout-btn" onclick="logoutUser()">Logout</span>
            `;
        }
    } else {
        container.innerHTML = `
            <a href="login.html" class="btn-gold-outline" style="padding: 8px 18px; font-size: 0.75rem;">Login</a>
        `;
    }
}

// Global Cart Badge Count Sync
function updateGlobalCartBadge(count) {
    const badge = document.getElementById('global-cart-badge');
    if (badge) {
        badge.textContent = count;
        badge.style.display = count > 0 ? 'flex' : 'none';
    }
}

async function syncGlobalCartCount() {
    const user = getSessionUser();
    if (!user || user.role === 'admin') {
        updateGlobalCartBadge(0);
        return;
    }

    try {
        const res = await fetch(`${API_BASE_URL}cart/`);
        if (res.ok) {
            const allItems = await res.json();
            const myItems = allItems.filter(item => item.customer_name === user.full_name);
            updateGlobalCartBadge(myItems.length);
        }
    } catch (err) {
        console.error("Cart badge sync failed:", err);
    }
}

// Global Add to Cart Handler
async function handleAddToCart(productName, price) {
    const user = getSessionUser();
    if (!user) {
        showToast("Please login as a customer to add items", "error");
        setTimeout(() => window.location.href = 'login.html', 1500);
        return;
    }

    if (user.role === 'admin') {
        showToast("Administrators cannot purchase items", "error");
        return;
    }

    try {
        // 1. Fetch current cart to check duplicate items
        const res = await fetch(`${API_BASE_URL}cart/`);
        if (!res.ok) throw new Error("Could not check current cart");

        const allItems = await res.json();
        const existingItem = allItems.find(
            item => item.customer_name === user.full_name && item.product_name === productName
        );

        if (existingItem) {
            // 2. If item already exists, update quantity (PUT)
            const newQty = existingItem.quantity + 1;
            const putPayload = {
                quantity: newQty,
                price: price,
                total_price: newQty * price
            };

            const putRes = await fetch(`${API_BASE_URL}cart/update/${existingItem.cart_id}/`, {
                method: 'PUT',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(putPayload)
            });

            if (putRes.ok) {
                showToast(`Increased quantity of ${productName} in bag`, "success");
                syncGlobalCartCount();
            } else {
                showToast("Failed to update item quantity", "error");
            }
        } else {
            // 3. Otherwise, add new item (POST)
            const postPayload = {
                customer_name: user.full_name,
                product_name: productName,
                quantity: 1,
                price: price,
                total_price: price
            };

            const postRes = await fetch(`${API_BASE_URL}cart/add/`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(postPayload)
            });

            if (postRes.ok) {
                showToast(`Added ${productName} to your bag`, "success");
                syncGlobalCartCount();
            } else {
                showToast("Failed to add product to bag", "error");
            }
        }
    } catch (err) {
        console.error(err);
        showToast("Failed to contact cart API", "error");
    }
}

// Populate Homepage Exclusives
async function loadHomeFeaturedProducts() {
    const section = document.getElementById('home-featured-products');
    if (!section) return;

    try {
        const res = await fetch(`${API_BASE_URL}products/`);
        if (res.ok) {
            const products = await res.json();
            // Display first 3 products
            const featured = products.slice(0, 3);
            
            section.innerHTML = '';
            featured.forEach(p => {
                const card = document.createElement('div');
                card.className = 'glass-card product-card';
                
                const isOutOfStock = p.stock <= 0;
                const stockText = isOutOfStock ? 'Out of Stock' : 'In Stock';
                const stockClass = isOutOfStock ? 'out-of-stock' : '';

                card.innerHTML = `
                    <div class="product-img-wrapper">
                        <img src="${p.image_url}" alt="${p.product_name}" class="product-img" onerror="this.src='https://images.unsplash.com/photo-1543087903-1ac2ec7aa8c5?w=500&q=80'">
                        <span class="product-badge">${p.category}</span>
                    </div>
                    <div class="product-info">
                        <div>
                            <p class="product-brand">${p.brand}</p>
                            <h3 class="product-name" title="${p.product_name}">${p.product_name}</h3>
                        </div>
                        <div>
                            <div class="product-meta">
                                <span class="product-price">₹${p.price.toFixed(0)}</span>
                                <span class="product-stock ${stockClass}">${stockText}</span>
                            </div>
                            <button class="product-action-btn" onclick="handleAddToCart('${p.product_name}', ${p.price})" ${isOutOfStock ? 'disabled style="border-color: #555; color: #555; cursor: not-allowed;"' : ''}>
                                ${isOutOfStock ? 'Unavailable' : 'Add to Bag'}
                            </button>
                        </div>
                    </div>
                `;
                section.appendChild(card);
            });
        }
    } catch (err) {
        console.error("Failed to load featured products:", err);
    }
}

// Fade out animation injection
const styleSheet = document.createElement("style");
styleSheet.innerText = `
    @keyframes fadeOut {
        from { opacity: 1; transform: scale(1); }
        to { opacity: 0; transform: scale(0.9); }
    }
`;
document.head.appendChild(styleSheet);

// Initialize layouts on page load
window.addEventListener('DOMContentLoaded', () => {
    updateAuthStatusUI();
    syncGlobalCartCount();
    loadHomeFeaturedProducts();
});
