// Native buttons in the selected citizen's information pane. Only policy words change on the UI thread;
// the simulation reads those atomically and continues to own all gathering orders and unit goals.
internal struct {
    ee_ui_form *form;
    ee_ui_control *bar, *button[2];
    void *vt[2][UI_EVENT_SLOTS];
    int enabled, range;
} g_gold_ui;

internal int gold_ui_allowed(ee_unit *u) {
    return u && unit_type_id(u) == 32 && unit_alive(u) && unit_get_owner(u) == local_player();
}
internal int gold_ui_selection(unsigned *ids, int max, int *enabled, int *range) {
    ee_player *pl = local_player();
    if (!pl || g_mp || g_set.vanilla_compatible || !player_is_human(pl)) return 0;
    void *group = player_get_ui_group(pl);
    unsigned n = group ? group_count(group) : 0;
    ee_unit *single = player_get_ui_unit(pl);
    int count = 0;
    *enabled = *range = -1;
    for (unsigned i = 0; i < n + (single != NULL); i++) {
        ee_unit *u = i < n ? group_get(group, i) : single;
        if (!gold_ui_allowed(u)) continue;
        unsigned id = (unsigned)unit_get_serial(u);
        int duplicate = 0;
        for (int j = 0; j < count; j++) if (ids[j] == id) { duplicate = 1; break; }
        if (duplicate || count == max) continue;
        unsigned bits = gold_policy_bits(u);
        int on = !(bits & 1), r = (int)(bits >> 1);
        if (!count) { *enabled = on; *range = r; }
        else { if (*enabled != on) *enabled = -2; if (*range != r) *range = -2; }
        ids[count++] = id;
    }
    return count;
}
internal int gold_ui_still(ee_ui_form *form) {
    if (g_gold_ui.form != form || !g_gold_ui.button[0] || !g_gold_ui.button[1]) return 0;
    int found = 0;
    for (unsigned i = 0, n = ui_form_control_count(form); i < n; i++) {
        ee_ui_control *c = ui_form_control_at(form, i);
        if (c == g_gold_ui.button[0] || c == g_gold_ui.button[1]) found++;
    }
    return found == 2;
}
internal void gold_ui_label(int which, int value) {
    char text[80];
    if (!which) snprintf(text, sizeof text, "Initiative: %s", value == -2 ? "Mixed" : value ? "ON" : "OFF");
    else if (value < 0) snprintf(text, sizeof text, "Search Range: Mixed");
    else snprintf(text, sizeof text, "Search Range: %u%%", g_gold_ranges[value]);
    __attribute__((aligned(8))) uint8_t w[GAME_STRING_ROOM];
    wstring_init_text(w, text);
    button_set_text(g_gold_ui.button[which], w, ui_get_font_label());
    wstring_free(w);
    ee_ui_label_text *t = ui_button_get_text((ee_ui_button *)g_gold_ui.button[which]);
    if (t) {
        ui_label_text_set_r(t, 0.99f); ui_label_text_set_g(t, !which && !value ? 0.55f : 0.96f); ui_label_text_set_b(t, 0.12f);
        ui_label_text_set_transparent(t, 1);
    }
}
internal uint32_t __thiscall gold_ui_click(void *ev, ee_ui_form *form, uint32_t arg) {
    (void)arg;
    if (!gold_ui_still(form)) return 0;
    int which = *(void **)ev == (void *)g_gold_ui.vt[1];
    unsigned ids[4096]; int enabled, range;
    int n = gold_ui_selection(ids, 4096, &enabled, &range);
    for (int i = 0; i < n; i++) {
        ee_unit *u = unit_by_id(ids[i]);
        if (!gold_ui_allowed(u)) continue;
        unsigned bits = gold_policy_bits(u);
        if (which) bits = (bits & 1) | ((unsigned)(range < 0 ? 2 : (range + 1) % 5) << 1);
        else bits = (bits & ~1u) | (enabled == 1 ? 1u : 0u);
        gold_policy_set(u, bits);
    }
    if (n) {
        gold_ui_selection(ids, 4096, &enabled, &range);
        gold_ui_label(0, enabled); gold_ui_label(1, range);
        g_gold_ui.enabled = enabled; g_gold_ui.range = range;
    }
    return 0;
}
internal void gold_ui_refresh(ee_icon_bar *bar) {
    ee_ui_control *anchor = (ee_ui_control *)bar;
    ee_ui_form *form = ui_control_get_form(anchor);
    if (!ui_form_is_game(form)) return;
    if (!gold_ui_still(form)) {
        int group = ui_form_group_of(form, anchor);
        if (group < 0) return;
        g_gold_ui.form = form; g_gold_ui.bar = anchor;
        for (int i = 0; i < 2; i++) {
            float sx = 1.0f, sy = (ui_control_get_bottom(anchor) - ui_control_get_top(anchor)) / 30.0f;
            for (unsigned j = 0, n = ui_form_control_count(form); j < n; j++) {
                ee_ui_control *c = ui_form_control_at(form, j);
                if (c && ui_control_get_id(c) == 272) { sx = ui_control_get_right(c) / 127.0f; break; }
            }
            if (sy <= 0) sy = 1.0f;
            float top = ui_control_get_top(anchor) - (36.0f - i * 18.0f) * sy;
            float rect[4] = { top + 16.0f * sy, 5.0f * sx, 127.0f * sx, top };
            ee_ui_control *b = button_new(ui_control_get_id(anchor), NULL, NULL, NULL, rect, form, ui_form_control_count(form), 2);
            void *ev = b ? ui_event_own(g_gold_ui.vt[i], (void *)gold_ui_click) : NULL;
            if (!b || !ev || ui_form_grow(form, b) < 0) return;
            float color[3] = { 0.08f, 0.08f, 0.06f };
            ui_control_set_bg_color(b, color); ui_control_set_bg_opacity(b, 0.9f);
            ui_button_on_click(b, ev); action_release(ev);
            ui_form_add_control(form, b, (unsigned long)group);
            g_gold_ui.button[i] = b;
        }
        g_gold_ui.enabled = g_gold_ui.range = -99;
        log_line("# gold initiative: native buttons created\n");
    }
    unsigned ids[4096]; int enabled, range;
    int n = gold_ui_selection(ids, 4096, &enabled, &range);
    for (int i = 0; i < 2; i++) {
        ui_control_set_display_mode(g_gold_ui.button[i], n ? 1 : 0);
        ui_control_set_dirty(g_gold_ui.button[i], 1);
    }
    if (!n) return;
    if (enabled != g_gold_ui.enabled) gold_ui_label(0, enabled);
    if (range != g_gold_ui.range) gold_ui_label(1, range);
    g_gold_ui.enabled = enabled; g_gold_ui.range = range;
}
