from django.shortcuts import get_object_or_404, redirect, render
from .models import Cliente, Tienda,Compra
from .forms import ClienteForm,TiendaForm, CompraForm
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required  # AGREGAR ESTA LÍNEA
from .models import Cliente, Tienda, Compra
from .forms import ClienteForm, TiendaForm, CompraForm


def pagina_principal(request):
    return render(request, 'inicio.html')
# ========== CLIENTES ==========

def listar_clientes(request):
    clientes = Cliente.objects.all()
    
    # SOLO AGREGA ESTAS 3 LÍNEAS
    puede_crear_cliente = request.user.has_perm('clientes.add_cliente')
    puede_editar_cliente = request.user.has_perm('clientes.change_cliente') 
    puede_eliminar_cliente = request.user.has_perm('clientes.delete_cliente')
    
    return render(request, 'listar_clientes.html', {
        'clientes': clientes,
        # AGREGA ESTOS 3 PARÁMETROS
        'puede_crear': puede_crear_cliente,
        'puede_editar': puede_editar_cliente,
        'puede_eliminar': puede_eliminar_cliente
    })




def crear_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
           Cliente.objects.create(
               nombre=form.cleaned_data['nombre'],
               email=form.cleaned_data['correo']
           )
           return redirect('listar_clientes')
    else:
        form = ClienteForm()
        return render(request, 'crear_cliente.html', {'form': form})
    
def eliminar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id_cliente=id)
    cliente.delete()
    return redirect('listar_clientes')

def editar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id_cliente=id)
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            cliente.nombre = form.cleaned_data['nombre']
            cliente.email = form.cleaned_data['correo']
            cliente.save()
            return redirect('listar_clientes')
    else:
        form = ClienteForm(initial={
            'nombre': cliente.nombre, 
            'correo': cliente.email
            })
    return render(request, 'editar_cliente.html', {'form': form, 'cliente': cliente})



# ========== TIENDAS ==========
def listar_tiendas(request):
    tiendas = Tienda.objects.all()
    return render(request, 'listar_tiendas.html', {'tiendas': tiendas})

def crear_tienda(request):
    if request.method == 'POST':
        form = TiendaForm(request.POST)
        if form.is_valid():
            Tienda.objects.create(
                nombre=form.cleaned_data['nombre'],
                direccion=form.cleaned_data['direccion']
            )
            return redirect('listar_tiendas')
    else:
        form = TiendaForm()
    return render(request, 'form_tienda.html', {'form': form, 'titulo': 'Crear Tienda'})

def editar_tienda(request, id):
    tienda = get_object_or_404(Tienda, id_tienda=id)
    if request.method == 'POST':
        form = TiendaForm(request.POST)
        if form.is_valid():
            tienda.nombre = form.cleaned_data['nombre']
            tienda.direccion = form.cleaned_data['direccion']
            tienda.save()
            return redirect('listar_tiendas')
    else:
        # CORRECCIÓN: Usar initial en lugar de instance
        form = TiendaForm(initial={
            'nombre': tienda.nombre,
            'direccion': tienda.direccion
        })
    return render(request, 'form_tienda.html', {'form': form, 'titulo': 'Editar Tienda'})

def eliminar_tienda(request, id):
    tienda = get_object_or_404(Tienda, id_tienda=id)
    tienda.delete()
    return redirect('listar_tiendas')




# ========== COMPRAS ==========
def listar_compras(request):
    compras = Compra.objects.all()
    return render(request, 'listar_compras.html', {'compras': compras})

def crear_compra(request):
    if request.method == 'POST':
        form = CompraForm(request.POST)
        if form.is_valid():
            # Obtener las instancias de Cliente y Tienda
            cliente = Cliente.objects.get(id_cliente=form.cleaned_data['id_cliente'])
            tienda = Tienda.objects.get(id_tienda=form.cleaned_data['id_tienda'])
            
            Compra.objects.create(
                fecha=form.cleaned_data['fecha'],
                monto=form.cleaned_data['monto'],
                cliente=cliente,
                tienda=tienda
            )
            return redirect('listar_compras')
    else:
        form = CompraForm()
    
    return render(request, 'form_compra.html', {
        'form': form, 
        'titulo': 'Crear Compra',
        'clientes': Cliente.objects.all(),
        'tiendas': Tienda.objects.all()
    })

def editar_compra(request, id):
    compra = get_object_or_404(Compra, id_compra=id)
    
    if request.method == 'POST':
        form = CompraForm(request.POST)
        if form.is_valid():
            # Obtener las instancias de Cliente y Tienda
            cliente = Cliente.objects.get(id_cliente=form.cleaned_data['id_cliente'])
            tienda = Tienda.objects.get(id_tienda=form.cleaned_data['id_tienda'])
            
            compra.fecha = form.cleaned_data['fecha']
            compra.monto = form.cleaned_data['monto']
            compra.cliente = cliente
            compra.tienda = tienda
            compra.save()
            return redirect('listar_compras')
    else:
        # CORRECCIÓN: Usar initial en lugar de instance
        form = CompraForm(initial={
            'fecha': compra.fecha,
            'monto': compra.monto,
            'id_cliente': compra.cliente.id_cliente,
            'id_tienda': compra.tienda.id_tienda
        })
    
    return render(request, 'form_compra.html', {
        'form': form, 
        'titulo': 'Editar Compra',
        'compra': compra,
        'clientes': Cliente.objects.all(),
        'tiendas': Tienda.objects.all()
    })



def eliminar_compra(request, id):
    compra = get_object_or_404(Compra, id_compra=id)
    compra.delete()
    return redirect('listar_compras')