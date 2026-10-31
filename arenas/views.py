from django.shortcuts import render
from games.db import execute_query


def arena_list(request):
    try:
        arenas = execute_query(
            'SELECT id, name, capacity, arena_kind FROM arenas ORDER BY name'
        )
        error = None
    except Exception:
        arenas = []
        error = 'Не удалось получить данные из базы.'
    return render(request, 'arenas/arena_list.html', {
        'arenas': arenas,
        'error': error,
    })
