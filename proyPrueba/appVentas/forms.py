from django import forms

class ClienteForm(forms.Form):
    nombre = forms.CharField(label="Nombre", required=True)
    correo = forms.EmailField(label="Correo", required=True)

class TiendaForm(forms.Form):
    nombre = forms.CharField(label="Nombre", required=True)
    direccion = forms.CharField(label="Dirección", required=True)

class CompraForm(forms.Form):
    fecha = forms.DateField(label="Fecha", widget=forms.DateInput(attrs={'type': 'date'}), required=True)
    monto = forms.DecimalField(label="Monto", required=True)
    id_cliente = forms.IntegerField(label="ID Cliente", required=True)
    id_tienda = forms.IntegerField(label="ID Tienda", required=True)