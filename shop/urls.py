from django.urls import path
from . import views

urlpatterns = [
    path("", views.login_view, name="login"),  # ✅ First page = Login
    path("logout/", views.logout_view, name="logout"),
    path("home/", views.home, name="home"),    # ✅ Move home to /home/
    path("search/", views.search, name="search"),
    path("cart/", views.cart, name="cart"),
    path("add-to-cart/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    path("remove-from-cart/<int:product_id>/", views.remove_from_cart, name="remove_from_cart"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
]
