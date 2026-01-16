from django.conf import settings
from django.urls import path
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from . import views

urlpatterns =[
    path('', views.home, name='home'),
    path('add_employee/', views.add_employee, name='add_employee'),
    path('update/<int:emp_id>/', views.update, name='update'),
    path('delete/<int:emp_id>/', views.delete_employee, name='delete'),
    path('detail/<int:emp_id>/', views.detail_employee, name='detail'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)