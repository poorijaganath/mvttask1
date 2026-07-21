from django.urls import path
from myapp import views

urlpatterns=[
    path('Add/',views.CreateProduct,name='Add'),
    path('',views.Getproduct,name="ProductList"),
    path('find/<int:id>/',views.findproduct,name="find"),
    path('edit/<int:id>/',views.editProduct,name='edit'),
    path('delete/<int:id>/',views.deleteproduct,name='delete'),

]