from django.urls import path
from .import views

app_name = "encuestas"

# urlpatterns = [
#     # /polls/
#     path("", views.index,name="index"),

#     # /polls/5/
#     path("<int:question_id>/", views.detail, name="detail"),

#     # /polls/5/results
#     path("<int:qiuestion_id>/results/", views.results, name="results"),

#     # /polls/5/vote/
#     path("<int:question_id>/vote/", views.vote, name="vote"),
# ]

urlpatterns = [
    # /polls/


    path('', views.IndexView.as_view(),name="inicio"),

    path("listar-encuestas/", views.ListarEncuestas,name="listar"),
    
    path("crear-encuesta/", views.CrearEncuesta, name="crear"),
    
    path("editar-encuesta/<int:id>/", views.EditarEncuesta, name="editar"),
    
    path("<int:id>/encuesta-opciones/", views.ListarOpcionesEncuesta, name="encuesta-opciones"),
    
    path("<int:id>/encuesta-opciones/crear/", views.CrearRespuestaEncuesta, name="crear-opciones-encuesta"),

    path("<int:id>/encuesta-opciones/editar/", views.EditarRespuestaEncuesta, name="editar-opciones-encuesta"),

    path("<int:id>/encuesta-opciones/eliminar/", views.EliminarRespuestaEncuesta, name="eliminar-opciones-encuesta"),

    # /encuestas/1/
    
    path("<int:pk>/", views.DetailView.as_view(), name="detalle"),

    # /polls/5/results
    path("<int:pk>/results/", views.ResultsView.as_view(), name="resultados"),

    # /polls/5/vote/
    path("<int:question_id>/vote/", views.vote, name="voto"),
]