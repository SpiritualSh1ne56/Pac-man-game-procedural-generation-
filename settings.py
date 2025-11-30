class Settings:
    width = 900
    height = 980
    window_x = 300
    window_y = 150
    fps = 60.0

    bg_color = (0, 0, 0, 255)

    # Заголовок окна
    title = "Pacman"

    # Параметры генерации случайной карты
    map_gen = {
        'room_spacing': 3,
        'room_size': 2,
        'chance_create_room': 1.0,
        'chance_horizontal_connection': 1.0,
        'chance_vertical_connection': 1.0,
        'chance_extra_passage': 0.5,
        'chance_turn_into_wall': 0.0,
        'energizer_count': 4,
        'min_passable_neighbors': 2,
    }

    # Настройки туннелей
    tunnels = {
        'enabled': True,
        'left_tunnel_rows': [7, 8],
        'right_tunnel_rows': [7, 8],
    }