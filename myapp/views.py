from django.shortcuts import render,redirect,get_object_or_404
from myapp.models import Products
from myapp.forms import ProductForm

# Create your views here.

def CreateProduct(request):
    form=ProductForm()
    if request.method=="POST":
        form=ProductForm(request.POST)
        if form.is_valid():
            form.save(commit=True)
            return redirect("ProductList")
    return render(request,'myapp/Add.html',{'form':form})

def Getproduct(request):
    Product=Products.objects.all()
    return render(request,'myapp/GetProduct.html',{'Products':Product})

def findproduct(request, id):
    product = Products.objects.get(Product_id=id)
    return render(request, 'myapp/find.html', {'product': product})

def editProduct(request, id):
    product = Products.objects.get(Product_id=id)

    form = ProductForm(instance=product)

    if request.method == "POST":
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('/')

    return render(request, 'myapp/edit.html', {'form': form})

def deleteproduct(request,id):
    Product=get_object_or_404(Products,Product_id=id)
    if request.method=="POST":
        Product.delete()
        return redirect('/')
    return render(request,'myapp/delete.html',{'Products':Product})