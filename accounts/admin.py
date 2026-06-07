from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import C4User

@admin.register(C4User)
class C4UserAdmin(UserAdmin):
    list_display = ('username', 'email', 'elo', 'wins', 'losses', 'draws', 'games_played')
    fieldsets = UserAdmin.fieldsets + (('Connect Four Stats', {'fields': ('elo','wins','losses','draws','games_played')}),)
