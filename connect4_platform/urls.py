from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('game/', include('connect4_game.urls')),
    path('profile/', include('connect4_game.profile_urls')),
    path('', RedirectView.as_view(url='/game/', permanent=False)),
]
