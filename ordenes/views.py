from django.shortcuts import render, redirect, get_object_or_404
from .models import Usuario
from .forms import UsuarioForm


def lista_usuarios(request):
    usuarios = Usuario.objects.all()
    return render(request, "usuarios/lista.html", {"usuarios": usuarios})


def crear_usuario(request):
    if request.method == "POST":
        formulario = UsuarioForm(request.POST)
        if formulario.is_valid():
            formulario.save()
            return redirect("lista_usuarios")
    else:
        formulario = UsuarioForm()

    return render(request, "usuarios/formulario.html", {"formulario": formulario})


def editar_usuario(request, id):
    usuario = get_object_or_404(Usuario, id=id)

    if request.method == "POST":
        formulario = UsuarioForm(request.POST, instance=usuario)
        if formulario.is_valid():
            formulario.save()
            return redirect("lista_usuarios")
    else:
        formulario = UsuarioForm(instance=usuario)

    return render(request, "usuarios/formulario.html", {"formulario": formulario})


def eliminar_usuario(request, id):
    usuario = get_object_or_404(Usuario, id=id)
    usuario.delete()
    return redirect("lista_usuarios")