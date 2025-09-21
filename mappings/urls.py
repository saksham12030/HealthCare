from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_mapping, name='create_mapping'),  # POST
    path('list/', views.list_mappings, name='list_mappings'),  # GET
    path('<int:patient_id>/doctors/', views.get_patient_doctors, name='get_patient_doctors'),  # GET
    path('<int:mapping_id>/delete/', views.delete_mapping, name='delete_mapping'),  # DELETE
]