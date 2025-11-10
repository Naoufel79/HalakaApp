from django.urls import path
from django.core.exceptions import PermissionDenied
from . import views


def permission_denied_view(request):
    raise PermissionDenied


urlpatterns = [

    path('', views.base, name='base'),
    path('base', views.base, name='base'),
    path('register/', views.register, name='register'),
    path('login_user/', views.login_user, name='login_user'),
    path('logout/', views.logout_user, name='logout_user'),
    path('contact/', views.ContactView.as_view(), name="contact"),
    path('mydegrees/', views.mydegrees, name="mydegrees"),
    path('403/', permission_denied_view),
    path('adddegree', views.show,name="adddegree"),
    path('edit/<int:id>', views.degree_update, name='edit'),
    path('update/<int:id>', views.update),
    path('delete/<int:id>', views.destroy),
    path('insertdegree', views.degree_create, name='insertdegree'),

]



