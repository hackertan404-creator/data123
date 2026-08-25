from  django.urls import  path
from  . import  views
urlpatterns=[
    path('',views.login),
    path('show/',views.show),
    path('img/',views.Img),
    path('xianshi/',views.fenxiang),
    path("liaotian/",views.liaotian),
    path("gongneng/",views.gongneng),
    path("GongNengQu/",views.GongNengQu)
]