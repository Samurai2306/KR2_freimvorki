from django.shortcuts import render
from games.db import execute_query


def home(request):
    try:
        games = execute_query('SELECT id FROM games')
        error = None
    except Exception:
        games = []
        error = 'Не удалось получить данные из базы.'
    return render(request, 'homepage/home.html', {
        'games': games,
        'error': error,
    })
