from django.db.models import F
from django.http import HttpResponse, HttpResponseRedirect, Http404
from django.shortcuts import render,get_object_or_404,redirect
from django.urls import reverse
from django.template import loader
from django.views import generic
from .models import Question, Choice

from .forms import EncuestaForm,RespuestaForm



# Create your views here.

class IndexView(generic.ListView):
    template_name = "encuestas/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        """Return the last five published questions."""
        return Question.objects.order_by("id")[:5]


# Listar encuestas
def ListarEncuestas(request):
    encuestas = Question.objects.prefetch_related("choice_set").all()
    return render(request,"encuestas/listar.html",{"encuestas":encuestas})

# Crear encuesta
def CrearEncuesta(request):
    if request.method == "POST":
        form = EncuestaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('encuestas:inicio')
    else:
        form = EncuestaForm()

    return render(request,'encuestas/crear.html',{'form': form})

# Editar encuesta
def EditarEncuesta(request,id):
    encuesta = get_object_or_404(Question, pk= id)
    if request.method == 'POST':
        form = EncuestaForm(request.POST, instance=encuesta)
        if(form.is_valid):
            form.save()
            return redirect('encuestas:inicio')
    else:
        form = EncuestaForm(instance=encuesta)
    
    return render(request,'encuestas/editar.html',{'form':form, 'encuesta':encuesta})
    

# Crear respuesta de encuesta
def CrearRespuestaEncuesta(request,id):
    encuesta = get_object_or_404(Question, pk= id)
    if request.method == "POST":
        form = RespuestaForm(request.POST)
        if form.is_valid():
            respuesta = form.save(commit=False)
            respuesta.question = encuesta
            respuesta.save()
            return redirect('encuestas:encuesta-opciones',id=encuesta.id)
    else:
        form = RespuestaForm()

    return render(request,'encuestas/crear-respuesta.html',{'form': form,'encuesta':encuesta})


#editar repuesta de la encuentsa

def EditarRespuestaEncuesta(request, id):
    choice = get_object_or_404(Choice, pk=id)
    question = choice.question  # la Question asociada

    if request.method == "POST":
        form = RespuestaForm(request.POST, instance=choice)
        if form.is_valid():
            form.save()
            return redirect('encuestas:encuesta-opciones', id=question.id)
    else:
        form = RespuestaForm(instance=choice)

    return render(request, 'encuestas/editar-respuesta.html', {
        'form': form,
        'encuesta': question,
        'choice': choice,
    })

def EliminarRespuestaEncuesta(request, id):
    choice = get_object_or_404(Choice, pk=id)
    question_id = choice.question.id
    choice.delete()
    return redirect('encuestas:encuesta-opciones',id=question_id)


class DetailView(generic.DetailView):
    model = Question
    template_name = "encuestas/detalle.html"



class ResultsView(generic.DetailView):
    model = Question
    template_name = "encuestas/results.html"
    
    
# Votar 
def vote(request, question_id):
    # return HttpResponse("Estas votando por la pregunta %s." % question_id)
    question = get_object_or_404(Question, pk=question_id)

    try:
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
        
    except (KeyError, Choice.DoesNotExist):
        return render(request,"encuestas/detail.html",{"question":question,"error_message":"No seleccionaste una eleccion.",},)
    else:
        selected_choice.votes=F("votes")+1
        
        selected_choice.save()

        return HttpResponseRedirect(reverse("encuestas:listar"))
    
    
    
def ListarOpcionesEncuesta(request,id):
    
    encuesta = get_object_or_404(Question, pk=id)
    opciones = encuesta.choice_set.all()
    
    return render(request,'encuestas/encuesta-opciones.html',{"encuesta":encuesta, "opciones":opciones})


