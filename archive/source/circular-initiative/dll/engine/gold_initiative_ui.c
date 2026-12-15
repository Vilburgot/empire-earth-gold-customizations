// Native buttons in the selected citizen's information pane. Only policy words change on the UI thread;
// the simulation reads those atomically and continues to own all gathering orders and unit goals.
internal struct {
    ee_ui_form *form;
    ee_ui_control *bar, *button[2];
    void *vt[2][UI_EVENT_SLOTS], *control_vt[2][UI_VT_ROOM];
    ee_bitmap *pictures[9][3];
    ui_control_draw_text_fn original_draw_text;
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
// Original medallions are loaded by the game's texture manager. The cache owns the constructor's
// reference; UIButton's native setters retain their own references and release replaced pictures.
internal ee_bitmap *gold_ui_picture(int state, int appearance, ee_ui_control *control) {
    static const char *names[] = { "initiative-on", "initiative-off", "initiative-mixed", "range-10", "range-15", "range-20", "range-30", "range-40", "range-mixed" };
    static const char *looks[] = { "normal", "hover", "pressed" };
    ee_bitmap *pic = g_gold_ui.pictures[state][appearance];
    uint32_t screen = ui_control_get_screen_index(control);
    if (!pic) {
        ee_ui_form *form = ui_control_get_form(control);
        struct { uint32_t kind, zero, value, zero2; uint8_t flag[4]; } desc = { 1, 0, uim_get_texture_desc_value(ui_form_get_manager(form)), 0, { 0, 0, 1, 1 } };
        char path[120];
        snprintf(path, sizeof path, "textures\\eegc\\%s-%s", names[state], looks[appearance]);
        __attribute__((aligned(8))) uint8_t name[GAME_STRING_ROOM];
        ustring_init(name); ustring_set(name, path);
        ee_texture_mgr *manager = rasterizer_get_texture_manager(ui_control_get_rasterizer(control), screen);
        ee_texture *texture = manager ? texture_mgr_load_texture(manager, name, &desc) : NULL;
        ustring_free(name);
        if (!texture) return NULL;
        ui_texture_for_button(texture);
        pic = game_new(0x30);
        if (!pic) return NULL;
        bitmap_init(pic); bitmap_set_texture(pic, texture, screen);
        g_gold_ui.pictures[state][appearance] = pic;
    }
    float rect[4] = { ui_control_get_bottom(control), ui_control_get_left(control), ui_control_get_right(control), ui_control_get_top(control) };
    float part[4] = { 127, 0, 127, 0 };
    bitmap_compute_stretched_coords_and_scale(pic, rect, rect, part, screen);
    ui_bitmap_location(pic, rect[1], rect[3]);
    return pic;
}
internal int gold_ui_label(int which, int value) {
    static void (__thiscall *set[3])(void *, void *);
    if (!set[0]) {
        HMODULE dll = GetModuleHandleA("Low-Level Engine.dll");
        set[0] = (void (__thiscall *)(void *, void *))(void *)GetProcAddress(dll, "?SetNormalBitmap@UIButton@@QAEXPAVGEBitmap@@@Z");
        set[1] = (void (__thiscall *)(void *, void *))(void *)GetProcAddress(dll, "?SetFocusedBitmap@UIButton@@QAEXPAVGEBitmap@@@Z");
        set[2] = (void (__thiscall *)(void *, void *))(void *)GetProcAddress(dll, "?SetPressedBitmap@UIButton@@QAEXPAVGEBitmap@@@Z");
    }
    int state = which ? (value < 0 ? 8 : 3 + value) : (value == -2 ? 2 : value ? 0 : 1), ok = 0;
    for (int i = 0; i < 3; i++) {
        ee_bitmap *pic = gold_ui_picture(state, i, g_gold_ui.button[which]);
        if (set[i] && pic) { set[i](g_gold_ui.button[which], pic); ok++; }
    }
    return ok == 3;
}
internal uint8_t __thiscall gold_ui_help(ee_ui_control *control, void *text) {
    char tip[512];
    if (control == g_gold_ui.button[0]) {
        const char *state = g_gold_ui.enabled == -2 ? "Mixed" : g_gold_ui.enabled ? "ON" : "OFF";
        snprintf(tip, sizeof tip, "Initiative %s: after 30 idle seconds, seek known stone/gold/iron mines. Click ON/OFF; orders stay.", state);
    } else {
        char range[32];
        if (g_gold_ui.range < 0) snprintf(range, sizeof range, "Mixed");
        else snprintf(range, sizeof range, "%u%%", g_gold_ranges[g_gold_ui.range]);
        snprintf(tip, sizeof tip, "Search Range %s of map side. Click: 10%%, 15%%, 20%% (default), 30%%, 40%%. Next search only.", range);
    }
    wstring_set(text, tip);
    return 1;
}
// MainGame paints parts of its own command background and 3D world viewport every frame. Keep these shown
// medallions always-dirty and draw them in the overlay/text pass so no native panel or terrain pass erases them.
internal int __thiscall gold_ui_draw(ee_ui_control *control) {
    int result = g_gold_ui.original_draw_text ? g_gold_ui.original_draw_text(control) : 0;
    ee_bitmap *pic = ui_button_picture_now(control);
    if (pic) {
        uint32_t screen = ui_control_get_screen_index(control);
        float rect[4] = { ui_control_get_bottom(control), ui_control_get_left(control), ui_control_get_right(control), ui_control_get_top(control) };
        float part[4] = { 127, 0, 127, 0 };
        bitmap_compute_stretched_coords_and_scale(pic, rect, rect, part, screen);
        ui_bitmap_location(pic, rect[1], rect[3]);
        rasterizer_draw_bitmap(ui_control_get_rasterizer(control), pic, screen);
    }
    return result;
}
internal ee_ui_control *gold_ui_anchor(ee_ui_form *form, int which) {
    unsigned id = which ? 325 : 327;
    for (unsigned j = 0, n = ui_form_control_count(form); j < n; j++) {
        ee_ui_control *c = ui_form_control_at(form, j);
        if (c && ui_control_get_id(c) == id) return c;
    }
    return NULL;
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
        if (gold_ui_label(0, enabled)) g_gold_ui.enabled = enabled;
        if (gold_ui_label(1, range)) g_gold_ui.range = range;
    }
    return 0;
}
internal void gold_ui_refresh(ee_icon_bar *bar) {
    ee_ui_control *anchor = (ee_ui_control *)bar;
    ee_ui_form *form = ui_control_get_form(anchor);
    if (!ui_form_is_game(form)) return;
    if (!gold_ui_still(form)) {
        ee_ui_control *slot = gold_ui_anchor(form, 0);
        int group = slot ? ui_form_group_of(form, slot) : -1;
        if (group < 0) return;
        g_gold_ui.form = form; g_gold_ui.bar = anchor;
        for (int i = 0; i < 2; i++) {
            slot = gold_ui_anchor(form, i);
            if (!slot) return;
            float rect[4] = { ui_control_get_bottom(slot), ui_control_get_left(slot), ui_control_get_right(slot), ui_control_get_top(slot) };
            ee_ui_control *b = button_new(47000u + (unsigned)i, NULL, NULL, NULL, rect, form, ui_form_control_count(form), 0);
            void *ev = b ? ui_event_own(g_gold_ui.vt[i], (void *)gold_ui_click) : NULL;
            if (!b || !ev || ui_form_grow(form, b) < 0) return;
            ui_control_vtable_copy(g_gold_ui.control_vt[i], b);
            *ui_vt_help_string(g_gold_ui.control_vt[i]) = (void *)gold_ui_help;
            g_gold_ui.original_draw_text = (ui_control_draw_text_fn)*ui_vt_draw_text(g_gold_ui.control_vt[i]);
            *ui_vt_draw_text(g_gold_ui.control_vt[i]) = (void *)gold_ui_draw;
            *(void ***)b = g_gold_ui.control_vt[i] + 1;
            ui_control_set_bg_opacity(b, 0.0f);
            ui_control_set_always_dirty(b, 1);
            ui_button_on_click(b, ev); action_release(ev);
            ui_form_add_control(form, b, (unsigned long)group);
            g_gold_ui.button[i] = b;
        }
        g_gold_ui.enabled = g_gold_ui.range = -99;
        log_line("# gold initiative: circular command buttons created\n");
    }
    unsigned ids[4096]; int enabled, range;
    int n = gold_ui_selection(ids, 4096, &enabled, &range);
    for (int i = 0; i < 2; i++) {
        ee_ui_control *slot = gold_ui_anchor(form, i), *b = g_gold_ui.button[i];
        if (slot && (ui_control_get_left(b) != ui_control_get_left(slot) || ui_control_get_top(b) != ui_control_get_top(slot) ||
                     ui_control_get_right(b) != ui_control_get_right(slot) || ui_control_get_bottom(b) != ui_control_get_bottom(slot))) {
            float rect[4] = { ui_control_get_bottom(slot), ui_control_get_left(slot), ui_control_get_right(slot), ui_control_get_top(slot) };
            ui_control_set_rectangle(b, rect);
        }
        ui_control_set_display_mode(b, n ? 1 : 0);
        ui_control_set_dirty(b, 1);
    }
    if (!n) return;
    if (enabled != g_gold_ui.enabled && gold_ui_label(0, enabled)) g_gold_ui.enabled = enabled;
    if (range != g_gold_ui.range && gold_ui_label(1, range)) g_gold_ui.range = range;
}
