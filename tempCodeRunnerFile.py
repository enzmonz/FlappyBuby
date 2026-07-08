while True:
    for event in pygame.event.get():
    if event.type == pygame.QUIT:
        pygame.quit()
        exit()

    # PIPE GENERATION
    if event.type == create_pipes_timer and game_state == "play" and not game_over:
        create_pipes()

    # ============================
    # KEYDOWN EVENTS ONLY
    # ============================
    if event.type == pygame.KEYDOWN:

        # -------- MENU CONTROLS --------
        if game_state == "menu":
            if event.key == pygame.K_a:
                selected_skin = (selected_skin - 1) % len(bird_skins)
            elif event.key == pygame.K_d:
                selected_skin = (selected_skin + 1) % len(bird_skins)
            elif event.key == pygame.K_RETURN:
                bird.img = bird_skins[selected_skin]
                game_state = "play"

        # -------- PLAY CONTROLS --------
        elif game_state == "play":
            if event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_x):
                velocity_y = -6
                bird_flap_sounds[selected_skin].play()

        # -------- GAME OVER CONTROLS --------
        elif game_state == "game_over":

            # Restart
            if event.key in (pygame.K_SPACE, pygame.K_RETURN):
                bird.y = bird_y
                velocity_y = 0
                pipes.clear()
                score = 0
                game_over = False
                played_game_over_sound = False
                bird.img = bird_skins[selected_skin]
                game_state = "play"

            # Return to Menu
            elif event.key == pygame.K_m:
                bird.y = bird_y
                velocity_y = 0
                pipes.clear()
                score = 0
                game_over = False
                played_game_over_sound = False
                game_state = "menu"