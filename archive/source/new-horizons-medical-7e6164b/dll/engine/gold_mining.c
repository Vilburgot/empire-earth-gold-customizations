// Gold Customizations: single-player human mining recovery; never takes a soldier's idle time as work permission.
#define GOLD_TRACK 65536
// Zero/unmatched entries mean the default: initiative on, range index 2 (20% of map width).
internal struct gold_policy { uint32_t serial, bits; } g_gold_policy[GOLD_TRACK];
internal const unsigned g_gold_ranges[5] = { 10, 15, 20, 30, 40 };
internal unsigned gold_policy_bits(ee_unit *u) {
    if (!u || unit_type_id(u) != 32) return 4;
    unsigned id = (unsigned)unit_get_serial(u);
    struct gold_policy *p = &g_gold_policy[id & (GOLD_TRACK - 1)];
    unsigned tag = (unsigned)os_atomic_cas((volatile LONG *)&p->serial, 0, 0);
    unsigned bits = (unsigned)os_atomic_cas((volatile LONG *)&p->bits, 0, 0);
    return tag == id && id && tag == (unsigned)os_atomic_cas((volatile LONG *)&p->serial, 0, 0) && (bits >> 1) < 5 ? bits : 4;
}
internal int gold_policy_set(ee_unit *u, unsigned bits) {
    if (!u || unit_type_id(u) != 32 || !unit_alive(u) || (bits >> 1) >= 5) return 0;
    unsigned id = (unsigned)unit_get_serial(u);
    struct gold_policy *p = &g_gold_policy[id & (GOLD_TRACK - 1)];
    os_atomic_xchg((volatile LONG *)&p->serial, 0);
    os_atomic_xchg((volatile LONG *)&p->bits, (LONG)bits);
    os_atomic_xchg((volatile LONG *)&p->serial, (LONG)id);
    return 1;
}
internal struct gold_worker {
    ee_unit *u;
    ee_goal *goal;
    int serial, amount, x, y;
    uint32_t progress, attempt;
} g_gold_worker[GOLD_TRACK];
internal uint32_t g_gold_time;
internal unsigned g_gold_auto, g_gold_retry;
internal struct { ee_unit *site; unsigned n; } g_gold_aim[GOLD_TRACK];
internal struct { ee_unit *site; unsigned serial; } g_gold_mines[8192];
internal int g_gold_mines_n;
internal uint32_t g_gold_mines_time;
internal void gold_mining_reset(void) {
    memset(g_gold_policy, 0, sizeof g_gold_policy);
    memset(g_gold_worker, 0, sizeof g_gold_worker);
    g_gold_time = g_gold_mines_time = 0; g_gold_mines_n = 0;
    g_gold_auto = g_gold_retry = 0;
}

internal int gold_mine_site(ee_unit *s) {
    ee_unit_type *td = s ? unit_get_type_data(s) : NULL;
    int r = td ? unit_type_get_resource_type(td) : 0;
    return r >= 4 && r <= 6 && unit_get_amount(s) > 0;
}
// Mineral objects are in tile lists, not the grid of moving units. Refresh once per ten simulated seconds.
internal void gold_mines_refresh(void) {
    uint32_t now = game_time();
    if (g_gold_mines_n && now >= g_gold_mines_time && now - g_gold_mines_time < 10000) return;
    g_gold_mines_time = now; g_gold_mines_n = 0;
    ee_map *map = game_map();
    int size = map ? (int)map_get_size(map) : 0;
    for (int y = 0; y < size; y++) for (int x = 0; x < size; x++) {
        ee_tile *tile = map_tile_of(map, x, y);
        for (void *node = tile ? tile_get_objects(tile) : NULL; node; node = tilenode_get_next(node)) {
            ee_unit *s = tilenode_get_object(node);
            if (!gold_mine_site(s) || unit_get_x(s) != x || unit_get_y(s) != y || g_gold_mines_n == 8192) continue;
            g_gold_mines[g_gold_mines_n].site = s;
            g_gold_mines[g_gold_mines_n++].serial = (unsigned)unit_get_serial(s);
        }
    }
}
// Count active workers of every owner and pending orders too; reserve a place as soon as an order is issued.
internal void gold_mine_count(void) {
    memset(g_gold_aim, 0, sizeof g_gold_aim);
    for (unsigned p = 1; p < game_player_count(); p++) {
        ee_player *pl = game_players()[p];
        FOR_PLAYER_UNITS(u, pl) {
            if (!unit_alive(u) || !unit_on_map(u)) continue;
            int type = unit_type_id(u);
            if (type != 32 && type != 480 && type != 170) continue;
            ee_goal *g = unit_get_goal(u);
            ee_unit *s = g && goal_is_gather(g) ? goal_get_site(g) : NULL;
            if (!gold_mine_site(s)) continue;
            unsigned k = (unsigned)unit_get_serial(s) & (GOLD_TRACK - 1);
            g_gold_aim[k].site = s; g_gold_aim[k].n++;
        }
    }
}
internal unsigned gold_mine_aim(ee_unit *s, ee_unit *except) {
    unsigned k = (unsigned)unit_get_serial(s) & (GOLD_TRACK - 1);
    unsigned n = g_gold_aim[k].site == s ? g_gold_aim[k].n : 0;
    ee_goal *g = except ? unit_get_goal(except) : NULL;
    if (n && g && goal_is_gather(g) && goal_get_site(g) == s) n--;
    unsigned busy = site_gatherers(s);
    return busy > n ? busy : n;
}
internal ee_unit *gold_mine_near(ee_unit *u, unsigned cap) {
    ee_player *pl = unit_get_owner(u);
    ivec2 from = unit_get_tile(u);
    int radius = (int)(map_get_size(game_map()) * g_gold_ranges[gold_policy_bits(u) >> 1] / 100), best = radius * radius + 1;
    unsigned land = map_area(from, 2);
    ee_unit *pick = NULL;
    for (int i = 0; i < g_gold_mines_n; i++) {
        ee_unit *s = object_by_id(g_gold_mines[i].serial);
        if (s != g_gold_mines[i].site) continue;
        if (!gold_mine_site(s) || !explored_by(s, pl)) continue;
        ivec2 at = unit_get_tile(s);
        int dx = at.x - from.x, dy = at.y - from.y, d = dx * dx + dy * dy;
        if (d >= best || d > radius * radius || gold_mine_aim(s, u) >= cap) continue;
        // A mine occupies blocked tiles: at least one adjacent tile must be on the citizen's land.
        int reach = 0;
        for (int y = -2; y <= 2 && !reach; y++)
            for (int x = -2; x <= 2; x++)
                if (land && map_area(iv2(at.x + x, at.y + y), 2) == land) { reach = 1; break; }
        if (!reach) continue;
        pick = s; best = d;
    }
    return pick;
}
internal void gold_mining_tick(void) {
    uint32_t now = game_time();
    if (!now || now == g_gold_time || (now > g_gold_time && now - g_gold_time < 1000)) return;
    if (now < g_gold_time) { memset(g_gold_worker, 0, sizeof g_gold_worker); g_gold_auto = g_gold_retry = 0; }
    g_gold_time = now;
    int humans = 0;
    for (unsigned p = 1; p < game_player_count(); p++) if (game_players()[p] && player_is_human(game_players()[p])) humans++;
    if (humans != 1 || g_set.vanilla_compatible) return;
    gold_mines_refresh();
    gold_mine_count();
    for (unsigned p = 1; p < game_player_count(); p++) {
        ee_player *pl = game_players()[p];
        if (!pl || !player_is_human(pl)) continue;
        unsigned cap = gold_mining_cap(pl);
        FOR_PLAYER_UNITS(u, pl) {
            int type = unit_type_id(u);
            if ((type != 32 && type != 480 && type != 170) || !unit_alive(u) || !unit_on_map(u)) continue;
            unsigned id = (unsigned)unit_get_serial(u);
            struct gold_worker *w = &g_gold_worker[id & (GOLD_TRACK - 1)];
            ee_goal *g = unit_get_goal(u);
            int x = unit_get_x(u), y = unit_get_y(u), amount = unit_get_amount(u);
            if (w->u != u || w->serial != (int)id || w->goal != g || w->x != x || w->y != y || w->amount != amount) {
                w->u = u; w->serial = (int)id; w->goal = g; w->x = x; w->y = y; w->amount = amount; w->progress = now;
                continue;
            }
            if (unit_get_frozen(u) || unit_get_busy(u)) continue;
            if (now - w->attempt < 10000) continue;
            if (g && goal_is_gather(g) && unit_orders(u) <= 1 && now - w->progress >= 12000) {
                ee_unit *s = goal_get_site(g);
                if (!gold_mine_site(s)) continue;
                unsigned working = site_gatherers(s);
                if (working && eeug_gather_get_gathering((eeug_gather *)g)) working--;
                // A pending manual order already owns its intent; other pending orders must not hide a real vacancy.
                if (working >= cap) continue;
                // A full carrier needs its storage, not another mining order.
                if (amount >= 10 && unit_drop_off(u)) { w->attempt = now; continue; }
                if (gold_gather_order(u, s)) { g_gold_retry++; w->attempt = now; w->progress = now; }
            } else if (!g && type == 32 && !(gold_policy_bits(u) & 1) && !amount && !unit_orders(u) && now - w->progress >= 30000) {
                ee_unit *s = gold_mine_near(u, cap);
                w->attempt = now;
                if (s && gold_gather_order(u, s)) {
                    unsigned k = (unsigned)unit_get_serial(s) & (GOLD_TRACK - 1);
                    g_gold_aim[k].site = s; g_gold_aim[k].n++;
                    g_gold_auto++; w->progress = now;
                }
            }
        }
    }
}

// Test pipe only: observations and explicit test orders, executed at the simulation's safe point.
internal void cmd_goldmine(char *out, const char *args) {
    char mode[16] = ""; unsigned id = 0, other = 0;
    sscanf(args, "%15s %u %u", mode, &id, &other);
    if (!strcmp(mode, "cap")) {
        ee_player *pl = id < game_player_count() ? game_players()[id] : NULL;
        if (pl && other >= 1 && other <= 64) gold_test_cap(pl, other);
        REPLY("cap=%u\n", pl ? gold_mining_cap(pl) : 0); return;
    }
    ee_unit *u = unit_by_id(id);
    if (!strcmp(mode, "select")) { REPLY("selected=%d\n", u ? select_unit_msg_send((int)id) : 0); return; }
    if (!strcmp(mode, "pair")) { uint32_t ids[2] = { id, other }; REPLY("selected=%d\n", select_these_send(ids, 2)); return; }
    if (!strcmp(mode, "probe")) {
        if (!u || unit_type_id(u) != 32) { REPLY("error: male citizen required\n"); return; }
        gold_mines_refresh(); gold_mine_count();
        unsigned percent = g_gold_ranges[gold_policy_bits(u) >> 1];
        ee_unit *s = gold_mine_near(u, gold_mining_cap(unit_get_owner(u)));
        REPLY("range=%u map=%u radius=%u pick=%u\n", percent, (unsigned)map_get_size(game_map()), (unsigned)map_get_size(game_map()) * percent / 100, s ? (unsigned)unit_get_serial(s) : 0); return;
    }
    if (!strcmp(mode, "initiative")) {
        int ok = gold_policy_set(u, (gold_policy_bits(u) & ~1u) | (other ? 0u : 1u));
        REPLY("policy=%d enabled=%u range=%u\n", ok, !(gold_policy_bits(u) & 1), g_gold_ranges[gold_policy_bits(u) >> 1]); return;
    }
    if (!strcmp(mode, "range")) {
        unsigned index = 0;
        while (index < 5 && g_gold_ranges[index] != other) index++;
        int ok = index < 5 ? gold_policy_set(u, (gold_policy_bits(u) & 1) | (index << 1)) : 0;
        REPLY("policy=%d enabled=%u range=%u\n", ok, !(gold_policy_bits(u) & 1), g_gold_ranges[gold_policy_bits(u) >> 1]); return;
    }
    if (!strcmp(mode, "stall")) {
        int ok = gold_stall_worker(u);
        REPLY("stalled=%d\n", ok); return;
    }
    if (!strcmp(mode, "attack")) {
        ee_unit *target = unit_by_id(other);
        int ok = gold_test_attack(u, target);
        REPLY("attack=%d hp=%.1f\n", ok, target ? (double)unit_get_hp(target) : 0); return;
    }
    if (!strcmp(mode, "order")) {
        ee_unit *s = object_by_id(other);
        REPLY("ordered=%d\n", u && gold_mine_site(s) ? gold_gather_order(u, s) : 0); return;
    }
    if (!strcmp(mode, "halt")) { if (u) unit_halt(u); REPLY("halted=%d\n", u != NULL); return; }
    REPLY("time=%u auto=%u retry=%u\n", game_time(), g_gold_auto, g_gold_retry);
    if (!strcmp(mode, "sites")) {
        gold_mines_refresh();
        for (int i = 0; i < g_gold_mines_n; i++) {
            ee_unit *s = object_by_id(g_gold_mines[i].serial);
            if (s == g_gold_mines[i].site && gold_mine_site(s)) REPLY("site=%u res=%d x=%d y=%d amount=%d workers=%u\n", (unsigned)unit_get_serial(s), unit_type_get_resource_type(unit_get_type_data(s)), unit_get_x(s), unit_get_y(s), unit_get_amount(s), site_gatherers(s));
        }
        return;
    }
    ee_player *pl = id < game_player_count() ? game_players()[id] : NULL;
    if (!pl) return;
    REPLY("P%u cap=%u human=%d stock=%d,%d,%d\n", id, gold_mining_cap(pl), player_is_human(pl), player_get_stock(pl, 4), player_get_stock(pl, 5), player_get_stock(pl, 6));
    FOR_PLAYER_UNITS(v, pl) {
        int t = unit_type_id(v);
        if (t != 32 && t != 480 && t != 170) continue;
        ee_goal *g = unit_get_goal(v);
        ee_unit *s = g && goal_is_gather(g) ? goal_get_site(g) : NULL;
        REPLY("unit=%u type=%d hp=%.1f x=%d y=%d load=%d state=%u goal=%s site=%u anim=%d frame=%d model=%d mine_model=%d initiative=%u range=%u\n", (unsigned)unit_get_serial(v), t, (double)unit_get_hp(v), unit_get_x(v), unit_get_y(v), unit_get_amount(v), unit_ai_state_id(v), g ? rtti_name(g) : "none", s ? (unsigned)unit_get_serial(s) : 0, unit_get_anim(v), unit_get_anim_frame(v), unit_get_model(v) != NULL, gold_anim_model(v, 9), !(gold_policy_bits(v) & 1), g_gold_ranges[gold_policy_bits(v) >> 1]);
    }
}
