// New Horizons: an ambulance uses the hospital's native healing effect, only after standing for two seconds.
#define NH_AMBULANCE 630
internal struct nh_medical_stop { uint32_t serial, moved; } g_nh_medical_stop[65536];
typedef void (__thiscall *nh_heal_tick_fn)(void *, ee_unit *, float);
typedef uint8_t (__thiscall *nh_heal_covers_fn)(void *, unsigned, ee_unit *, const void *);
internal nh_heal_tick_fn g_nh_heal_tick;
internal nh_heal_covers_fn g_nh_heal_covers;
internal int g_nh_medical_hooks;

internal int nh_ambulance_ready(void *effect) {
    ee_unit *source = *(ee_unit **)((uint8_t *)effect + 0x14);
    if (!source || unit_type_id(source) != NH_AMBULANCE) return 1;
    unsigned serial = (unsigned)unit_get_serial(source), now = game_time();
    struct nh_medical_stop *stop = &g_nh_medical_stop[serial & 65535];
    if (stop->serial != serial || now < stop->moved) { stop->serial = serial; stop->moved = now; }
    if (unit_get_speed(source) > 0.01f) { stop->moved = now; return 0; }
    return now - stop->moved >= 2000;
}
internal void __thiscall nh_heal_tick(void *effect, ee_unit *target, float elapsed) {
    if (nh_ambulance_ready(effect)) g_nh_heal_tick(effect, target, elapsed);
}
internal uint8_t __thiscall nh_heal_covers(void *effect, unsigned player, ee_unit *target, const void *point) {
    return nh_ambulance_ready(effect) ? g_nh_heal_covers(effect, player, target, point) : 0;
}
internal void nh_medical_install(void) {
    uintptr_t table = build_is("aoc") ? 0x84BAEC : 0x835A40;
    uintptr_t tick = build_is("aoc") ? 0x67AD56 : 0x6636AD;
    uintptr_t covers = build_is("aoc") ? 0x67AD20 : 0x663677;
    if (*(uintptr_t *)(table + 18 * 4) != tick || *(uintptr_t *)(table + 2 * 4) != covers) return;
    g_nh_heal_tick = (nh_heal_tick_fn)tick;
    g_nh_heal_covers = (nh_heal_covers_fn)covers;
    g_nh_medical_hooks = patch_vtable(table, 18, tick, nh_heal_tick) && patch_vtable(table, 2, covers, nh_heal_covers);
}

// Observations and explicit injuries in the existing test pipe; no orders are changed by inspection.
internal void cmd_newh(char *out, const char *args) {
    char mode[16] = ""; unsigned id = 0, amount = 0;
    sscanf(args, "%15s %u %u", mode, &id, &amount);
    if (!strcmp(mode, "give")) {
        ee_player *pl = id < game_player_count() ? game_players()[id] : NULL;
        if (pl) for (int r=2;r<7;r++) player_set_stock(pl,r,player_get_stock(pl,r)+(int)amount);
        REPLY("given=%d\n", pl != NULL); return;
    }
    if (!strcmp(mode, "hooks")) { REPLY("ambulance_hooks=%d\n", g_nh_medical_hooks); return; }
    ee_unit *u = unit_by_id(id);
    if (!strcmp(mode, "queue")) {
        if (!u || !type_data(amount)) { REPLY("missing\n"); return; }
        ee_player *pl = unit_get_owner(u);
        ee_tech *tech = tech_tree_lookup(player_get_tech_tree(pl), unit_type_get_tech(type_data(amount)));
        REPLY("available=%d queueable=%d stock=%d,%d", tech ? tech_available(tech) : -1, tech ? tech_get_queueable(tech) : -1, player_get_stock(pl,5), player_get_stock(pl,6));
        unit_enqueue(u,unit_type_get_tech(type_data(amount)),0);
        REPLY(" after=%d,%d\n",player_get_stock(pl,5),player_get_stock(pl,6)); return;
    }
    if (!strcmp(mode, "hurt")) {
        if (u && amount) unit_set_hp(u, (int)amount);
        REPLY("hp=%d\n", u ? unit_get_hp(u) : -1); return;
    }
    if (!strcmp(mode, "stop")) {
        if (u) unit_halt(u);
        REPLY("stopped=%d\n", u != NULL); return;
    }
    if (!strcmp(mode, "info")) {
        if (!u) { REPLY("missing\n"); return; }
        ee_unit_stats *s = unit_get_stats(u);
        REPLY("unit=%u type=%d hp=%d speed=%.4f maxspeed=%.4f area=%.4f gfx=%08x model=%d anim=%d frame=%d state=%u\n",
              id, unit_type_id(u), unit_get_hp(u), (double)unit_get_speed(u), (double)unit_stats_get_speed(s),
              (double)unit_stats_get_area(s), (unsigned)(uintptr_t)unit_stats_get_gfx(s), unit_get_model(u) != NULL,
              unit_get_anim(u), unit_get_anim_frame(u), unit_ai_state_id(u));
        return;
    }
    if (!strcmp(mode, "list")) {
        ee_player *pl = id < game_player_count() ? game_players()[id] : NULL;
        if (!pl) return;
        FOR_PLAYER_UNITS(v, pl) {
            REPLY("unit=%u type=%d hp=%d x=%d y=%d speed=%.3f\n", (unsigned)unit_get_serial(v), unit_type_id(v), unit_get_hp(v), unit_get_x(v), unit_get_y(v), (double)unit_get_speed(v));
        }
    }
}
