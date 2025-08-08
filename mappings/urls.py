from django.urls import path
from .views import MappingListCreateView, MappingDetailView, PatientDoctorListView

urlpatterns = [
    path('', MappingListCreateView.as_view(), name='mapping-list-create'),
    path('<int:id>/', MappingDetailView.as_view(), name='mapping-detail'),
    path('patient/<int:patient_id>/', PatientDoctorListView.as_view(), name='patient-doctor-list'),
]
