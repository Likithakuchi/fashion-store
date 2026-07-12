from django.urls import path
import views

urlpatterns = [
    # Customer Management endpoints
    path('customers/add/', views.add_customer_view, name='add_customer'),
    path('customers/', views.get_customers_view, name='get_customers'),
    path('customers/update/<int:id>/', views.update_customer_view, name='update_customer'),
    path('customers/delete/<int:id>/', views.delete_customer_view, name='delete_customer'),
    
    # Category Management endpoints
    path('categories/add/', views.add_category_view, name='add_category'),
    path('categories/', views.get_categories_view, name='get_categories'),
    path('categories/update/<int:id>/', views.update_category_view, name='update_category'),
    path('categories/delete/<int:id>/', views.delete_category_view, name='delete_category'),
    
    # Product Management endpoints
    path('products/add/', views.add_product_view, name='add_product'),
    path('products/', views.get_products_view, name='get_products'),
    path('products/update/<int:id>/', views.update_product_view, name='update_product'),
    path('products/delete/<int:id>/', views.delete_product_view, name='delete_product'),
    
    # Shopping Cart Management endpoints
    path('cart/add/', views.add_cart_item_view, name='add_cart_item'),
    path('cart/', views.get_cart_view, name='get_cart'),
    path('cart/update/<int:id>/', views.update_cart_item_view, name='update_cart_item'),
    path('cart/delete/<int:id>/', views.delete_cart_item_view, name='delete_cart_item'),
    
    # Order Management endpoints
    path('orders/add/', views.add_order_view, name='add_order'),
    path('orders/', views.get_orders_view, name='get_orders'),
    path('orders/update/<int:id>/', views.update_order_view, name='update_order'),
    path('orders/delete/<int:id>/', views.delete_order_view, name='delete_order'),
]
