from django.shortcuts import render
from django.http import Http404
from .db import execute_query, execute_query_one

SORT_OPTIONS = {
    'date_desc': 'g.start_date DESC',
    'date_asc': 'g.start_date ASC',
    'players_desc': 'g.players DESC',
    'players_asc': 'g.players ASC',
}


def game_list(request):
    players = request.GET.get('players', '')
    sort = request.GET.get('sort', 'date_desc')
    limit = request.GET.get('limit', '20')

    order_by = SORT_OPTIONS.get(sort, SORT_OPTIONS['date_desc'])
    try:
        limit_val = max(1, min(int(limit), 100))
    except ValueError:
        limit_val = 20

    sql = f'''
        SELECT g.*, a.name AS arena_name, a.capacity, a.arena_kind
        FROM games g
        JOIN arenas a ON g.arena_id = a.id
        WHERE g.players >= ?
        ORDER BY {order_by}
        LIMIT ?
    '''
    try:
        min_players = int(players) if players != '' else 0
        games = execute_query(sql, (min_players, limit_val))
        error = None
    except Exception:
        games = []
        error = 'Не удалось получить данные из базы.'

    return render(request, 'games/game_list.html', {
        'games': games,
        'players': players,
        'sort': sort,
        'limit': limit_val,
        'error': error,
    })


def game_detail(request, slug):
    try:
        game = execute_query_one(
            '''
            SELECT g.*, a.name AS arena_name, a.capacity, a.arena_kind
            FROM games g
            JOIN arenas a ON g.arena_id = a.id
            WHERE g.slug = ?
            ''',
            (slug,),
        )
    except Exception:
        return render(request, 'games/game_detail.html', {
            'error': 'Не удалось получить данные из базы.',
        })
    if game is None:
        raise Http404('Игра не найдена')
    return render(request, 'games/game_detail.html', {'game': game})


def statistics(request):
    try:
        stats = execute_query(
            '''
            SELECT game_mode, COUNT(*) AS cnt
            FROM games
            GROUP BY game_mode
            HAVING COUNT(*) > 1
            '''
        )
        error = None
    except Exception:
        stats = []
        error = 'Не удалось получить данные из базы.'
    return render(request, 'games/statistics.html', {
        'stats': stats,
        'error': error,
    })
