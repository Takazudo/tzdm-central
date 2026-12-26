uint32_t tzdm_wide_bytes(Index abi, Index features) {
    return abi == playbackAbi && !(features & ~supportedFeatures) ? sizeof(Scratch) : 0;
}

Scratch* tzdm_wide_buffer(tzdm_engine* e) { return e ? &e->scratch : nullptr; }

int tzdm_validate_wide(const void* image, Index bytes) {
    Plan plan{};
    return decode(plan, image, bytes);
}

static int submit(tzdm_engine* e, const void* image, Index bytes, Stage mode) {
    Plan plan{};
    if (const int error = decode(plan, image, bytes)) return error;
    return stage(e, &plan, mode);
}

int tzdm_stage_wide_remap(tzdm_engine* e, const void* image, Index bytes) {
    return submit(e, image, bytes, Stage::remap);
}

int tzdm_stage_wide_reset(tzdm_engine* e, const void* image, Index bytes) {
    return submit(e, image, bytes, Stage::reset);
}
