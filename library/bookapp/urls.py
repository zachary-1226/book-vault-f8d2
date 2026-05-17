from django.urls import path
from django.views.generic import RedirectView
from .import views

urlpatterns=[
    path('', RedirectView.as_view(url='s1/', permanent=True)),
    path('b1/',views.bookview,name="bookform_url"),
    path('s1/',views.showview,name="show_url"),
    path('u1/<int:id>/',views.updateview,name="update_url"),
    path('d1/<int:id>/',views.deleteview,name="delete_url")
]