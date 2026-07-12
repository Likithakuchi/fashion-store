// Admin Dashboard Controller

const adminUser = getSessionUser();

// Security check on load
function verifyAdminAccess() {
    const unauthView = document.getElementById('admin-unauthorized-view');
    const mainView = document.getElementById('admin-main-view');

    if (!adminUser || adminUser.role !== 'admin') {
        if (unauthView) unauthView.style.display = 'block';
        if (mainView) mainView.style.display = 'none';
    } else {
        if (unauthView) unauthView.style.display = 'none';
        if (mainView) mainView.style.display = 'block';
        
        // Initial tab load
        loadCustomers();
    }
}

// Tab panel switcher
function switchTab(tabName, element) {
    // Set active tab styling
    document.querySelectorAll('.sidebar-tab').forEach(tab => tab.classList.remove('active'));
    element.classList.add('active');

    // Display correct panel
    document.querySelectorAll('.admin-panel-div').forEach(panel => panel.style.display = 'none');
    document.getElementById(`panel-${tabName}`).style.display = 'block';

    // Load correct records
    if (tabName === 'customers') loadCustomers();
    else if (tabName === 'categories') loadCategories();
    else if (tabName === 'products') loadProducts();
    else if (tabName === 'orders') loadOrders();
}

// Modal Toggle Helpers
function closeAllModals() {
    document.querySelectorAll('.modal-overlay').forEach(modal => modal.classList.remove('active'));
}

// --- Customer Management ---
async function loadCustomers() {
    try {
        const res = await fetch(`${API_BASE_URL}customers/`);
        if (!res.ok) throw new Error("Could not retrieve customer database");
        
        const customers = await res.json();
        const tbody = document.getElementById('table-body-customers');
        tbody.innerHTML = '';

        if (customers.length === 0) {
            tbody.innerHTML = '<tr><td colspan="7" style="text-align:center; color:var(--text-muted);">No customer profiles found.</td></tr>';
            return;
        }

        customers.forEach(cust => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td><strong>${cust.customer_id}</strong></td>
                <td>${cust.full_name}</td>
                <td>${cust.email}</td>
                <td>${cust.phone}</td>
                <td>${cust.address}</td>
                <td>${cust.city}</td>
                <td>
                    <div class="action-icons">
                        <i class="fa-solid fa-user-pen action-icon edit" onclick="editCustomer(${cust.customer_id}, '${cust.full_name.replace(/'/g, "\\'")}', '${cust.email}', '${cust.phone}', '${cust.address.replace(/'/g, "\\'")}', '${cust.city.replace(/'/g, "\\'")}')" title="Edit"></i>
                        <i class="fa-solid fa-user-minus action-icon delete" onclick="deleteCustomer(${cust.customer_id})" title="Delete"></i>
                    </div>
                </td>
            `;
            tbody.appendChild(tr);
        });
    } catch (err) {
        console.error(err);
        showToast("Failed to fetch customers directory", "error");
    }
}

function openCustomerModal(mode, id = '', name = '', email = '', phone = '', address = '', city = '') {
    const overlay = document.getElementById('modal-customer-overlay');
    const title = document.getElementById('cust-modal-title');
    const form = document.getElementById('cust-modal-form');

    document.getElementById('cust-modal-id').value = id;
    document.getElementById('cust-form-name').value = name;
    document.getElementById('cust-form-email').value = email;
    document.getElementById('cust-form-phone').value = phone;
    document.getElementById('cust-form-address').value = address;
    document.getElementById('cust-form-city').value = city;

    title.textContent = mode === 'add' ? "Add New Customer Profile" : `Edit Customer Profile #${id}`;
    overlay.classList.add('active');
}

function editCustomer(id, name, email, phone, address, city) {
    openCustomerModal('edit', id, name, email, phone, address, city);
}

document.getElementById('cust-modal-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const id = document.getElementById('cust-modal-id').value;
    const name = document.getElementById('cust-form-name').value.trim();
    const email = document.getElementById('cust-form-email').value.trim();
    const phone = document.getElementById('cust-form-phone').value.trim();
    const address = document.getElementById('cust-form-address').value.trim();
    const city = document.getElementById('cust-form-city').value.trim();

    const payload = { full_name: name, email, phone, address, city };
    
    // Add/edit check
    const isEdit = id !== '';
    const url = isEdit ? `${API_BASE_URL}customers/update/${id}/` : `${API_BASE_URL}customers/add/`;
    const method = isEdit ? 'PUT' : 'POST';

    try {
        const response = await fetch(url, {
            method: method,
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        if (response.ok) {
            showToast(isEdit ? "Customer updated successfully!" : "Customer added successfully!", "success");
            closeAllModals();
            loadCustomers();
        } else {
            const data = await response.json();
            showToast(data.error || "Failed to save profile", "error");
        }
    } catch (err) {
        console.error(err);
        showToast("Connection to backend server failed", "error");
    }
});

async function deleteCustomer(id) {
    if (!confirm(`Are you sure you want to delete customer #${id}?`)) return;

    try {
        const res = await fetch(`${API_BASE_URL}customers/delete/${id}/`, {
            method: 'DELETE'
        });

        if (res.ok) {
            showToast("Customer deleted successfully!", "success");
            loadCustomers();
        } else {
            showToast("Failed to delete customer", "error");
        }
    } catch (err) {
        console.error(err);
        showToast("Connection to backend server failed", "error");
    }
}


// --- Category Management ---
async function loadCategories() {
    try {
        const res = await fetch(`${API_BASE_URL}categories/`);
        if (!res.ok) throw new Error("Could not retrieve categories directory");
        
        const categories = await res.json();
        const tbody = document.getElementById('table-body-categories');
        tbody.innerHTML = '';

        if (categories.length === 0) {
            tbody.innerHTML = '<tr><td colspan="4" style="text-align:center; color:var(--text-muted);">No categories found.</td></tr>';
            return;
        }

        categories.forEach(cat => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td><strong>${cat.category_id}</strong></td>
                <td>${cat.category_name}</td>
                <td>${cat.description}</td>
                <td>
                    <div class="action-icons">
                        <i class="fa-solid fa-pen-to-square action-icon edit" onclick="editCategory(${cat.category_id}, '${cat.category_name.replace(/'/g, "\\'")}', '${cat.description.replace(/'/g, "\\'")}')" title="Edit"></i>
                        <i class="fa-solid fa-trash-can action-icon delete" onclick="deleteCategory(${cat.category_id})" title="Delete"></i>
                    </div>
                </td>
            `;
            tbody.appendChild(tr);
        });
    } catch (err) {
        console.error(err);
        showToast("Failed to fetch categories list", "error");
    }
}

function openCategoryModal(mode, id = '', name = '', description = '') {
    const overlay = document.getElementById('modal-category-overlay');
    const title = document.getElementById('cat-modal-title');
    const form = document.getElementById('cat-modal-form');

    document.getElementById('cat-modal-id').value = id;
    document.getElementById('cat-form-name').value = name;
    document.getElementById('cat-form-desc').value = description;

    title.textContent = mode === 'add' ? "Add New Category" : `Edit Category #${id}`;
    overlay.classList.add('active');
}

function editCategory(id, name, desc) {
    openCategoryModal('edit', id, name, desc);
}

document.getElementById('cat-modal-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const id = document.getElementById('cat-modal-id').value;
    const name = document.getElementById('cat-form-name').value.trim();
    const desc = document.getElementById('cat-form-desc').value.trim();

    const payload = { category_name: name, description: desc };
    const isEdit = id !== '';
    const url = isEdit ? `${API_BASE_URL}categories/update/${id}/` : `${API_BASE_URL}categories/add/`;
    const method = isEdit ? 'PUT' : 'POST';

    try {
        const response = await fetch(url, {
            method: method,
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        if (response.ok) {
            showToast(isEdit ? "Category updated successfully!" : "Category added successfully!", "success");
            closeAllModals();
            loadCategories();
        } else {
            const data = await response.json();
            showToast(data.error || "Failed to save category", "error");
        }
    } catch (err) {
        console.error(err);
        showToast("Connection to backend server failed", "error");
    }
});

async function deleteCategory(id) {
    if (!confirm(`Are you sure you want to delete category #${id}?`)) return;

    try {
        const res = await fetch(`${API_BASE_URL}categories/delete/${id}/`, {
            method: 'DELETE'
        });

        if (res.ok) {
            showToast("Category deleted successfully!", "success");
            loadCategories();
        } else {
            showToast("Failed to delete category", "error");
        }
    } catch (err) {
        console.error(err);
        showToast("Connection to backend server failed", "error");
    }
}


// --- Product Management ---
async function loadProducts() {
    try {
        const res = await fetch(`${API_BASE_URL}products/`);
        if (!res.ok) throw new Error("Could not load products catalog");
        
        const products = await res.json();
        const tbody = document.getElementById('table-body-products');
        tbody.innerHTML = '';

        if (products.length === 0) {
            tbody.innerHTML = '<tr><td colspan="9" style="text-align:center; color:var(--text-muted);">No products found.</td></tr>';
            return;
        }

        products.forEach(p => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td><strong>${p.product_id}</strong></td>
                <td><img src="${p.image_url}" alt="${p.product_name}" style="width:45px; height:55px; object-fit:cover; border-radius:4px; border: 1px solid var(--card-border);" onerror="this.src='https://images.unsplash.com/photo-1543087903-1ac2ec7aa8c5?w=500&q=80'"></td>
                <td>${p.product_name}</td>
                <td><span class="status-badge processing" style="font-size:0.7rem; border-radius:4px;">${p.category}</span></td>
                <td>${p.brand}</td>
                <td>${p.size} / ${p.color}</td>
                <td><span style="color:var(--gold); font-weight:600;">₹${p.price.toFixed(0)}</span></td>
                <td>${p.stock}</td>
                <td>
                    <div class="action-icons">
                        <i class="fa-solid fa-pen action-icon edit" onclick="editProduct(${p.product_id}, '${p.product_name.replace(/'/g, "\\'")}', '${p.category.replace(/'/g, "\\'")}', '${p.brand.replace(/'/g, "\\'")}', '${p.size}', '${p.color}', ${p.price}, ${p.stock}, '${p.image_url}')" title="Edit"></i>
                        <i class="fa-solid fa-trash action-icon delete" onclick="deleteProduct(${p.product_id})" title="Delete"></i>
                    </div>
                </td>
            `;
            tbody.appendChild(tr);
        });
    } catch (err) {
        console.error(err);
        showToast("Failed to fetch product catalog", "error");
    }
}

async function populateCategoriesDropdown(selectedVal = '') {
    const select = document.getElementById('prod-form-category');
    select.innerHTML = '';

    try {
        const res = await fetch(`${API_BASE_URL}categories/`);
        if (res.ok) {
            const categories = await res.json();
            categories.forEach(cat => {
                const opt = document.createElement('option');
                opt.value = cat.category_name;
                opt.textContent = cat.category_name;
                if (cat.category_name === selectedVal) opt.selected = true;
                select.appendChild(opt);
            });
        }
    } catch (e) {
        console.error("Failed to populate categories dropdown", e);
    }
}

function openProductModal(mode, id = '', name = '', category = '', brand = '', size = '', color = '', price = '', stock = '', imageUrl = '') {
    const overlay = document.getElementById('modal-product-overlay');
    const title = document.getElementById('prod-modal-title');
    const form = document.getElementById('prod-modal-form');

    document.getElementById('prod-modal-id').value = id;
    document.getElementById('prod-form-name').value = name;
    document.getElementById('prod-form-brand').value = brand;
    document.getElementById('prod-form-size').value = size;
    document.getElementById('prod-form-color').value = color;
    document.getElementById('prod-form-price').value = price;
    document.getElementById('prod-form-stock').value = stock;
    document.getElementById('prod-form-image').value = imageUrl;

    populateCategoriesDropdown(category);

    title.textContent = mode === 'add' ? "Add New Fashion Apparel" : `Edit Fashion Apparel #${id}`;
    overlay.classList.add('active');
}

function editProduct(id, name, category, brand, size, color, price, stock, imageUrl) {
    openProductModal('edit', id, name, category, brand, size, color, price, stock, imageUrl);
}

document.getElementById('prod-modal-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const id = document.getElementById('prod-modal-id').value;
    const name = document.getElementById('prod-form-name').value.trim();
    const category = document.getElementById('prod-form-category').value;
    const brand = document.getElementById('prod-form-brand').value.trim();
    const size = document.getElementById('prod-form-size').value.trim();
    const color = document.getElementById('prod-form-color').value.trim();
    const price = parseFloat(document.getElementById('prod-form-price').value);
    const stock = parseInt(document.getElementById('prod-form-stock').value);
    const image_url = document.getElementById('prod-form-image').value.trim();

    const payload = { product_name: name, category, brand, size, color, price, stock, image_url };
    const isEdit = id !== '';
    const url = isEdit ? `${API_BASE_URL}products/update/${id}/` : `${API_BASE_URL}products/add/`;
    const method = isEdit ? 'PUT' : 'POST';

    try {
        const response = await fetch(url, {
            method: method,
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        if (response.ok) {
            showToast(isEdit ? "Product updated successfully!" : "Product added successfully!", "success");
            closeAllModals();
            loadProducts();
        } else {
            const data = await response.json();
            showToast(data.error || "Failed to save product", "error");
        }
    } catch (err) {
        console.error(err);
        showToast("Connection to backend server failed", "error");
    }
});

async function deleteProduct(id) {
    if (!confirm(`Are you sure you want to delete product #${id}?`)) return;

    try {
        const res = await fetch(`${API_BASE_URL}products/delete/${id}/`, {
            method: 'DELETE'
        });

        if (res.ok) {
            showToast("Product deleted successfully!", "success");
            loadProducts();
        } else {
            showToast("Failed to delete product", "error");
        }
    } catch (err) {
        console.error(err);
        showToast("Connection to backend server failed", "error");
    }
}


// --- Order Management ---
async function loadOrders() {
    try {
        const res = await fetch(`${API_BASE_URL}orders/`);
        if (!res.ok) throw new Error("Could not retrieve orders directory");
        
        const orders = await res.json();
        const tbody = document.getElementById('table-body-orders');
        tbody.innerHTML = '';

        if (orders.length === 0) {
            tbody.innerHTML = '<tr><td colspan="8" style="text-align:center; color:var(--text-muted);">No orders found.</td></tr>';
            return;
        }

        // Sort descending by order_id
        orders.sort((a, b) => b.order_id - a.order_id);

        orders.forEach(ord => {
            const tr = document.createElement('tr');
            
            const payStatusClass = ord.payment_status.toLowerCase();
            const delStatusClass = ord.delivery_status.toLowerCase().replace(/\s+/g, '');

            tr.innerHTML = `
                <td><strong>#${ord.order_id}</strong></td>
                <td>${ord.customer_name}</td>
                <td>${ord.order_date}</td>
                <td>${ord.payment_method}</td>
                <td><span class="status-badge ${payStatusClass}">${ord.payment_status}</span></td>
                <td><span class="status-badge ${delStatusClass}">${ord.delivery_status}</span></td>
                <td><span style="color:var(--gold); font-weight:600;">₹${ord.total_amount.toFixed(0)}</span></td>
                <td>
                    <div class="action-icons">
                        <i class="fa-solid fa-file-invoice action-icon edit" onclick="editOrder(${ord.order_id}, '${ord.payment_status}', '${ord.delivery_status}')" title="Modify Status"></i>
                        <i class="fa-solid fa-trash-can action-icon delete" onclick="deleteOrder(${ord.order_id})" title="Delete Record"></i>
                    </div>
                </td>
            `;
            tbody.appendChild(tr);
        });
    } catch (err) {
        console.error(err);
        showToast("Failed to fetch order list", "error");
    }
}

function openOrderModal(id, paymentStatus, deliveryStatus) {
    const overlay = document.getElementById('modal-order-overlay');
    const title = document.getElementById('order-modal-title');

    document.getElementById('order-modal-id').value = id;
    document.getElementById('order-form-payment').value = paymentStatus;
    document.getElementById('order-form-delivery').value = deliveryStatus;

    title.textContent = `Modify Order #${id}`;
    overlay.classList.add('active');
}

function editOrder(id, payStatus, delStatus) {
    openOrderModal(id, payStatus, delStatus);
}

document.getElementById('order-modal-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const id = document.getElementById('order-modal-id').value;
    const payment = document.getElementById('order-form-payment').value;
    const delivery = document.getElementById('order-form-delivery').value;

    const payload = { payment_status: payment, delivery_status: delivery };

    try {
        const response = await fetch(`${API_BASE_URL}orders/update/${id}/`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        if (response.ok) {
            showToast("Order status updated successfully!", "success");
            closeAllModals();
            loadOrders();
        } else {
            const data = await response.json();
            showToast(data.error || "Failed to update order status", "error");
        }
    } catch (err) {
        console.error(err);
        showToast("Connection to backend server failed", "error");
    }
});

async function deleteOrder(id) {
    if (!confirm(`Are you sure you want to delete order record #${id}?`)) return;

    try {
        const res = await fetch(`${API_BASE_URL}orders/delete/${id}/`, {
            method: 'DELETE'
        });

        if (res.ok) {
            showToast("Order record deleted!", "success");
            loadOrders();
        } else {
            showToast("Failed to delete order record", "error");
        }
    } catch (err) {
        console.error(err);
        showToast("Connection to backend server failed", "error");
    }
}

// Start admin controller
window.addEventListener('DOMContentLoaded', verifyAdminAccess);
