from django.db.models import F
from django.http import HttpResponse, HttpResponseRedirect, Http404
from django.shortcuts import render,get_object_or_404
from django.urls import reverse
from django.template import loader
from .models import Question,Choice



# Create your views here.
def index(request):
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    # output = ", ".join([q.question_text for q in latest_question_list])
    # return HttpResponse("Hola mundo desde el index de polls")
    # return HttpResponse(output)
    template = loader.get_template("encuestas/index.html")
    context = {"latest_question_list": latest_question_list}
    # return HttpResponse(template.render(context,request))
    return render(request, "encuestas/index.html",context)

def detail(request, question_id):
    #try:
    #    question = Question.objects.get(pk=question_id)
    #except Question.DoesNotExist:
    #    raise Http404("Pregunta no existe")
    # return render(request, "polls/detail.html",{"question":question})
    # return HttpResponse("Estas observando una pregunta %s." % question_id)
    question = get_object_or_404(Question, pk=question_id)
    return render(request,"encuestas/detail.html",{"question":question})

def results(request, question_id):
    # response ="Estas observando los resultado de la pregunta %s."
    # return HttpResponse(response % question_id)

    question = get_object_or_404(Question,pk=question_id)
    return render(request,"encuestas/results.html",{"question":question})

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

        return HttpResponseRedirect(reverse("encuestas:results", args=(question.id,)))


