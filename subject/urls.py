from django.urls import path
from .views import (
    list_subjects,
    get_subject,
    create_subject,
    delete_subject,
    update_isAprobado,
    update_isFinalAprobado,
    update_cuandoVence,
    update_isCorrelativasAprobadas,
)

urlpatterns = [
    path('', list_subjects),                             # GET /subjects/
    path('<int:id>/', get_subject),                      # GET /subjects/1/
    path('create/', create_subject),                     # POST /subjects/create/
    path('<int:id>/delete/', delete_subject),            # DELETE /subjects/1/delete/

    path('<int:id>/aprobar/', update_isAprobado),        # PUT /subjects/1/aprobar/
    path('<int:id>/final/', update_isFinalAprobado),     # PUT /subjects/1/final/
    path('<int:id>/vence/', update_cuandoVence),         # PUT /subjects/1/vence/
    path('<int:id>/correlativas/', update_isCorrelativasAprobadas),  # PUT /subjects/1/correlativas/
]
