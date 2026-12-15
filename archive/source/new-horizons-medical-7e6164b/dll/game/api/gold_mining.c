// Gold Customizations: the native gather constructor and the AoC player's mining limit.
internal int gold_mining_install(void) {
    if (!build_is("aoc")) return 1;
    // EEUGGather's free-room count: 2 * straight + diagonal. With the 16-worker bonus, use two per diagonal too.
    // EAX diagonal, ECX straight, EBX site, [EBP+8] worker. Preserve EDX and flags; resume after the six replaced bytes.
    const uint8_t code[] = {
        0x9c, 0x52, 0x8b, 0x55, 0x08, 0x8b, 0x52, 0x18, 0x83, 0xba, 0xe4, 0x0a, 0x00, 0x00, 0x10,
        0x72, 0x14, 0x8b, 0x53, 0x38, 0x83, 0xfa, 0x04, 0x72, 0x0c, 0x83, 0xfa, 0x06, 0x77, 0x07,
        0x8d, 0x04, 0x08, 0x01, 0xc0, 0xeb, 0x03, 0x8d, 0x04, 0x48, 0x5a, 0x9d, 0x89, 0x45, 0x0c,
        0x68, 0xfc, 0x37, 0x62, 0x00, 0xc3
    };
    const uint8_t expected[] = { 0x8d, 0x04, 0x48, 0x89, 0x45, 0x0c };
    void *hook = VirtualAlloc(NULL, sizeof code, MEM_COMMIT | MEM_RESERVE, PAGE_EXECUTE_READWRITE), *orig = NULL;
    if (!hook) return 0;
    memcpy(hook, code, sizeof code);
    FlushInstructionCache(GetCurrentProcess(), hook, sizeof code);
    int ok = patch_entry(0x6237F6, expected, sizeof expected, hook, &orig);
    if (!ok) VirtualFree(hook, 0, MEM_RELEASE);
    log_line("# gold mining: AoC diagonal work places %s\n", ok ? "expanded" : "PATCH FAILED");
    return ok;
}
internal unsigned gold_mining_cap(ee_player *pl) {
    unsigned cap = build_is("aoc") && pl ? FIELD(pl, 0xAE4, unsigned) : table_value(0x16);
    return cap >= 1 && cap <= 64 ? cap : table_value(0x16);
}
internal int gold_gather_order(ee_unit *u, ee_unit *site) {
    void *mem = game_new(0x44);
    if (!mem) return 0;
    uintptr_t ctor = build_is("aoc") ? 0x621E95 : 0x60F6A4;
    ee_goal *g = ((ee_goal *(__thiscall *)(void *, ee_unit *, ee_unit *, int))ctor)(mem, site, NULL, 1);
    unit_halt(u);
    unit_assign_goal(u, g, 0, 0);
    unit_set_resource(u, unit_type_get_resource_type(unit_get_type_data(site)));
    unit_set_state(u, 0xFB7);
    unit_type_goal_assigned(unit_get_type_data(u), u);
    return 1;
}
internal void gold_test_cap(ee_player *pl, unsigned cap) {
    if (build_is("aoc")) {
        if (cap == 16) apply_civ_attribute((void *)(uintptr_t)0x92F660, 47, player_get_index(pl));
        else FIELD(pl, 0xAE4, unsigned) = cap;
    }
}
internal int gold_anim_model(ee_unit *u, int slot) {
    ee_dmg_model *gfx = unit_graphics(u);
    return gfx && FIELD(gfx, (build_is("aoc") ? 0x244 : 0x234) + slot * 4, void *) != NULL;
}
internal int gold_stall_worker(ee_unit *u) {
    ee_goal *g = u ? unit_get_goal(u) : NULL;
    if (!g || !goal_is_gather(g)) return 0;
    unit_set_gathered(u, NULL);
    eeug_gather_set_gathering((eeug_gather *)g, 0);
    eeug_gather_set_waiting((eeug_gather *)g, 1);
    unit_set_state(u, (int)value_unit_state_idle);
    return 1;
}
internal int gold_test_attack(ee_unit *u, ee_unit *target) {
    if (!u || !target) return 0;
    void *mem = game_new(value_goal_size_goal_attack);
    if (!mem) return 0;
    unit_halt(u);
    ee_goal *g = goal_attack_init(mem, u, target);
    unit_assign_goal(u, g, 0, 0);
    unit_set_state(u, 2013);
    unit_type_goal_assigned(unit_get_type_data(u), u);
    return 1;
}
