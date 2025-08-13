from django.urls import path
from webapp.views import add_travel, travel_list, others_travel_list, index

urlpatterns = [
    # path('', IndexView.as_view(), name='index'),
    path("travels/", travel_list, name="travel_list"),
    path("travels/add/", add_travel, name="add_travel"),
    path('travels/others/', others_travel_list, name='others_travel_list'),
    path('', index, name='index'),
]