#include "json.hpp"
#include <algorithm>
#include <cmath>
#include <set>

namespace tzdm::native {
using namespace wire;
namespace {

static_assert(sizeof(tzdm_plan) == 3088 && sizeof(tzdm_node) == 96);
static_assert(TZDM_NODES == 32 && TZDM_CABLES == 64 && TZDM_ID == 48 && TZDM_ABI2 == 2);
static_assert(sizeof(tzdm_reading) == 40 && TZDM_PROBES == 8);

using std::string;
using std::to_string;
using Names = std::set<string>;

const Value& schema() {
    static const Value descriptor = parse(
#include "descriptor.inc"
    );
    return descriptor;
}

void fields(const Value& value, const string& path, Names required, Names optional = {}) {
    check(value.is<Object>(), "SHAPE", path);
    for (const auto& [key, _] : std::get<Object>(value))
        check(required.erase(key) || optional.count(key), "SHAPE", path);
    check(required.empty(), "SHAPE", path);
}

void sameKeys(const Value& value, const string& path, const Value& spec) {
    Names names;
    for (const auto& [key, _] : std::get<Object>(spec)) names.insert(key);
    fields(value, path, std::move(names));
}

const List& list(const Value& value, std::string_view path, size_t max) {
    check(value.is<List>(), "SHAPE", path);
    check(value.list().size() <= max, "CAPACITY", path);
    return value.list();
}

double range(const Value& value, const string& path, double min, double max, bool integer = false) {
    check(value.is<double>() && value.number() >= min && value.number() <= max &&
          (!integer || std::trunc(value.number()) == value.number()), "RANGE", path);
    return value.number();
}

// JSON strings are decoded into UTF-8. Count as JS String.length before
// checking the individual address components. Four-byte code points use two
// UTF-16 units. An unpaired escaped surrogate occupies one three-byte sequence.
size_t utf16Length(std::string_view decoded) {
    size_t units = 0;
    for (unsigned char byte : decoded) {
        if ((byte & 0xc0) != 0x80) units += byte >= 0xf0 ? 2 : 1;
    }
    return units;
}

const string& identifier(const Value& value, std::string_view path) {
    const auto& id = value.text();
    check(!id.empty() && id.size() <= TZDM_ID && id[0] >= 'a' && id[0] <= 'z' &&
          id.find_first_not_of("abcdefghijklmnopqrstuvwxyz0123456789-") == string::npos, "ID", path);
    return id;
}

const Value& tuple(const Value& m, std::string_view path) {
    for (const auto& t : schema()["registry"].list())
        if (t["variant"]["model"] == m["model"] && t["model"]["revision"] == m["revision"]) return t;
    throw Error{"TUPLE", string(path)};
}

void camera(const Value& c, const string& path) {
    const auto& limits = schema()["limits"];
    const double bound = limits["coordinate"].number();
    range(c["panX"], path + "/panX", -bound, bound);
    range(c["panY"], path + "/panY", -bound, bound);
    range(c["zoom"], path + "/zoom", limits["minZoom"].number(), limits["maxZoom"].number());
}

using Instances = std::map<string, const Value*>;

void positions(const Value& items, const Instances& nodes, const string& base, bool partial) {
    const auto bound = schema()["limits"]["coordinate"].number();
    Names seen;
    int i = 0;
    for (auto& p : list(items, base, TZDM_NODES)) {
        const auto path = base + "/" + to_string(i++);
        fields(p, path, {"id", "x", "y"});
        const auto& id = p["id"].text();
        check(nodes.count(id) && seen.insert(id).second, "PLACEMENT", path + "/id");
        range(p["x"], path + "/x", -bound, bound);
        range(p["y"], path + "/y", -bound, bound);
    }
    check(partial || seen.size() == nodes.size(), "PLACEMENT", base);
}

void layout(const Value& l, const Instances& nodes) {
    fields(l, "/layout", {"rack", "diagram", "cameras"});
    const auto& rack = l["rack"];
    fields(rack, "/layout/rack", {"rows", "placements"});
    struct Row { double units, hp; std::set<int> used; };
    std::map<string, Row> rows;
    int i = 0;
    for (auto& row : list(rack["rows"], "/layout/rack/rows", 32)) {
        const string path = "/layout/rack/rows/" + to_string(i++);
        fields(row, path, {"id", "u", "hp"});
        const auto& id = identifier(row["id"], path + "/id");
        check(!rows.count(id), "DUPLICATE", path + "/id");
        check(row["u"] == Value(1) || row["u"] == Value(3), "RANGE", path + "/u");
        rows[id] = {row["u"].number(), range(row["hp"], path + "/hp", 1, 512, true), {}};
    }
    Names placed;
    i = 0;
    const string base = "/layout/rack/placements";
    for (auto& p : list(rack["placements"], base, TZDM_NODES)) {
        const auto path = base + "/" + to_string(i++);
        fields(p, path, {"id", "row", "left", "locked"});
        const auto& id = p["id"].text();
        check(nodes.count(id) && placed.insert(id).second, "PLACEMENT", path + "/id");
        const auto& variant = (*nodes.at(id))["variant"];
        auto found = rows.find(p["row"].text());
        check(found != rows.end() && found->second.units == variant["units"].number(), "PLACEMENT", path + "/row");
        check(p["locked"].is<bool>(), "SHAPE", path + "/locked");
        auto& row = found->second;
        int hp = int(variant["hp"].number());
        int left = int(range(p["left"], path + "/left", 0, row.hp - hp, true));
        for (int x = left; x < left + hp; ++x) check(row.used.insert(x).second, "OVERLAP", path);
    }
    check(placed.size() == nodes.size(), "PLACEMENT", base);
    fields(l["diagram"], "/layout/diagram", {"positions"});
    positions(l["diagram"]["positions"], nodes, "/layout/diagram/positions", false);
    fields(l["cameras"], "/layout/cameras", {"rack", "diagram"});
    for (string key : {"rack", "diagram"}) {
        auto path = "/layout/cameras/" + key;
        fields(l["cameras"][key], path, {"panX", "panY", "zoom"});
        camera(l["cameras"][key], path);
    }
}

// The study has its own fixed slots and wave selection. Its source order
// does not determine the rack execution order or cable IDs.
Value study(const Value& source) {
    fields(source, "", {"format", "version", "profile", "modules", "cables", "monitor"});
    check(source["profile"].text() == "fold-study.1" && source["monitor"].text() == "tone.out", "LEGACY");
    const auto& items = list(source["modules"], "", 3);
    List modules, cables;
    for (const auto& [id, name] : std::initializer_list<std::pair<string, string>>{
            {"source", "tzdm-osc"}, {"motion", "tzdm-ar"}, {"tone", "tzdm-fold"}}) {
        auto it = std::find_if(items.begin(), items.end(), [&](auto& m) { return m["id"].text() == id; });
        check(it != items.end() && (*it)["model"].text() == name && (*it)["revision"] == Value(1), "LEGACY");
        fields(*it, "", {"id", "model", "revision", "params"});
        auto m = std::get<Object>(*it);
        const auto& t = tuple(*it, "");
        m["variant"] = t["variant"]["id"];
        m["variantRevision"] = t["variant"]["revision"];
        m["dspRevision"] = t["model"]["dspRevision"];
        m["fixed"] = t["model"]["fixed"];
        modules.emplace_back(std::move(m));
    }
    bool wave = false, route = false;
    for (const auto& c : list(source["cables"], "", 2)) {
        fields(c, "", {"from", "to"});
        const auto& from = c["from"].text();
        const auto& to = c["to"].text();
        if (!wave && to == "tone.in" && from.find("source.") == 0) {
            wave = true; // exact active output checked by wiring below
            cables.insert(cables.begin(), c);
        } else {
            check(!route && from == "motion.env" && (to == "tone.fold-cv" || to == "tone.bias-cv"), "LEGACY");
            route = true;
            cables.push_back(c);
        }
    }
    check(wave, "LEGACY");
    return Object{{"format", "tzdm.rack"}, {"version", 1},
        {"sound", Object{{"modules", modules}, {"cables", cables}, {"monitor", "tone.out"}}}};
}

// Seed missing positions by upstream layer. Mutual reachability collapses
// a feedback component. Saved positions win even over a lower ASCII ID.
Value migrateLayout(const Value& sound, const Value& view, const Instances& nodes) {
    List placements, diagram;
    int left = 0;
    for (auto& m : sound["modules"].list()) {
        placements.emplace_back(Object{{"id", m["id"]}, {"row", "row-1"}, {"left", left}, {"locked", false}});
        left += int((*nodes.at(m["id"].text()))["variant"]["hp"].number());
    }
    const Object home{{"panX", 0}, {"panY", 0}, {"zoom", 1}};
    std::map<string, Value> saved;
    std::set<std::pair<double, double>> occupied;
    auto camera = home;
    if (view.is<Object>()) {
        camera = std::get<Object>(view);
        camera.erase("positions");
        for (auto& p : view["positions"].list()) {
            saved[p["id"].text()] = p;
            occupied.emplace(p["x"].number(), p["y"].number());
        }
    }
    std::map<string, Names> reach;
    for (auto& [id, _] : nodes) reach[id].insert(id);
    for (auto& c : sound["cables"].list()) {
        auto src = c["from"].text(), dst = c["to"].text();
        auto id = src.substr(0, src.find('.'));
        if (nodes.count(id)) reach[id].insert(dst.substr(0, dst.find('.')));
    }
    for (const auto& [id, downstream] : reach)
        for (auto& [from, targets] : reach)
            if (id != from && targets.count(id)) targets.insert(downstream.begin(), downstream.end());
    std::map<string, int> layer;
    for (size_t n = 0; n < nodes.size(); ++n)
        for (const auto& [src, dests] : reach)
            for (auto& dst : dests)
                if (!reach.at(dst).count(src)) layer[dst] = std::max(layer[dst], layer[src] + 1);
    for (const auto& [id, _] : nodes) {
        int x = layer[id] * 360, y = 0;
        if (saved.count(id)) diagram.push_back(saved.at(id));
        else {
            while (!occupied.emplace(x, y).second) y += 320;
            diagram.emplace_back(Object{{"id", id}, {"x", x}, {"y", y}});
        }
    }
    List rows{Object{{"id", "row-1"}, {"u", 3}, {"hp", std::max(84, left)}}};
    return Object{{"rack", Object{{"rows", rows}, {"placements", placements}}},
                  {"diagram", Object{{"positions", diagram}}},
                  {"cameras", Object{{"rack", home}, {"diagram", camera}}}};
}

struct Builder {
    Document doc;
    Instances nodes;
    Names ids;
    std::map<string, Target> controls;

    void modules(const Value& items, bool v1) {
        auto& plan = doc.plan;
        for (auto& m : list(items, "/sound/modules", TZDM_NODES)) {
            const string path = "/sound/modules/" + to_string(plan.count);
            fields(m, path, {"id", "model", "revision", "dspRevision", "variant", "variantRevision", "fixed", "params"});
            const auto& id = identifier(m["id"], path + "/id");
            check(ids.insert(id).second, "DUPLICATE", path + "/id");
            const auto& t = tuple(m, path);
            nodes[id] = &t;
            auto& node = plan.nodes[plan.count];
            std::copy(id.begin(), id.end(), node.id);
            node.model = uint32_t(t["code"].number());
            const auto& model = t["model"];
            check((!v1 || node.model <= TZDM_FOLD) && m["variant"] == t["variant"]["id"] &&
                m["variantRevision"] == t["variant"]["revision"] &&
                m["dspRevision"] == model["dspRevision"], "TUPLE", path);
            sameKeys(m["fixed"], path + "/fixed", model["fixed"]);
            for (auto& [name, fixed] : std::get<Object>(model["fixed"]))
                check(m["fixed"][name] == fixed, "TUPLE", path + "/fixed/" + name);
            sameKeys(m["params"], path + "/params", model["params"]);
            for (string group : {"params", "inputs", "outputs"}) {
                const auto& slots = t["slots"][group].list();
                for (uint32_t j = 0; j < slots.size(); ++j) {
                    if (slots[j].is<std::nullptr_t>()) continue;
                    const auto& key = slots[j].text();
                    const auto address = id + "." + key;
                    if (group == "params") {
                        const auto& spec = model["params"][key];
                        const double min = spec["min"].number(), max = spec["max"].number();
                        node.param[j] = range(m["params"][key], path + "/params/" + key, min, max);
                        controls[address] = {Target::mapped, plan.count, j, min, max};
                    } else if (group == "inputs") doc.probes[address] = TZDM_INPUT_BASE + 3 * plan.count + j;
                    else doc.probes[address] = 1 + 8 * plan.count + j;
                }
            }
            ++plan.count;
        }
        if (!v1)
            for (auto& [name, source] : std::get<Object>(schema()["sources"]))
                doc.probes[name] = uint32_t(source["address"].number());
    }

    uint32_t socket(const Value& value, const string& path, bool input, bool monitor = false) const {
        auto found = doc.probes.find(value.text());
        check(found != doc.probes.end() && (!monitor || found->second < TZDM_PITCH || found->second > TZDM_CC1), "PORT", path);
        check((found->second >= TZDM_INPUT_BASE) == input, "DIRECTION", path);
        return found->second;
    }

    // Validate physical occupancy before lowering to the plan. Legacy
    // fan-out remains a separate, immutable image with its original ABI.
    bool wiring(Value& sound, bool old, bool v1) {
        auto& plan = doc.plan;
        Names used;
        List groups;
        std::map<string, size_t> origins;
        auto& edges = sound.object().at("cables");
        list(edges, "/sound/cables", TZDM_CABLES);
        int next = 1, i = 0;
        for (auto& c : edges.list()) {
            const string path = "/sound/cables/" + to_string(i++);
            if (old) {
                fields(c, path, {"from", "to"});
                while (ids.count("cable-" + to_string(next))) ++next;
                c.object()["id"] = "cable-" + to_string(next++);
            } else fields(c, path, {"id", "from", "to"});
            const auto& id = identifier(c["id"], path + "/id");
            check(ids.insert(id).second, "DUPLICATE", path + "/id");
            socket(c["from"], path + "/from", false);
            const auto& from = c["from"].text();
            check(old || used.insert(from).second, "OCCUPIED_OUT", path + "/from");
            socket(c["to"], path + "/to", true);
            check(used.insert(c["to"].text()).second, "OCCUPIED_IN", path + "/to");
            if (old) {
                if (origins.emplace(from, groups.size()).second)
                    groups.emplace_back(Object{{"from", from}, {"destinations", List{}}});
                groups[origins.at(from)].object().at("destinations").list().emplace_back(
                    Object{{"id", id}, {"to", c["to"]}});
            }
        }
        List conflicts;
        for (auto& group : groups)
            if (group["destinations"].list().size() > 1) conflicts.push_back(std::move(group));
        doc.conflicts = canonical(conflicts);
        const bool legacy = !conflicts.empty();
        plan.abi = legacy && v1 ? TZDM_ABI : TZDM_ABI2;
        const auto output = [&](uint32_t address) {
            return plan.abi == TZDM_ABI ? 1 + 4 * ((address - 1) / 8) + (address - 1) % 8 : address;
        };
        if (!sound["monitor"].is<std::nullptr_t>())
            plan.monitor = output(socket(sound["monitor"], "/sound/monitor", false, true));
        for (auto& c : edges.list()) {
            auto address = output(doc.probes.at(c["from"].text()));
            auto dest = doc.probes.at(c["to"].text()) - TZDM_INPUT_BASE;
            if (legacy) plan.nodes[dest / 3].input[dest % 3] = address;
            else check(tzdm_connect_physical(&plan, sizeof plan, address, dest / 3, dest % 3) == TZDM_OK, "PORT");
        }
        if (legacy) doc.probes.clear();
        check((legacy ? tzdm_validate(&plan) : tzdm_validate_physical(&plan, sizeof plan)) == TZDM_OK, "TUPLE");
        return legacy;
    }

    void bindings(const Value& b, bool old) {
        fields(b, "/bindings", {"legacy", "macros"});
        auto& legacy = list(b["legacy"], "/bindings/legacy", 32);
        auto& macros = list(b["macros"], "/bindings/macros", macroCount);
        Names targets, opaque;
        for (bool macro : {false, true}) {
            int i = 0;
            for (auto& item : macro ? macros : legacy) {
                auto path = (macro ? "/bindings/macros/" : "/bindings/legacy/") + to_string(i++);
                Names keys = macro ? Names{"slot", "target"} : Names{"id", "kind", "target"};
                bool orphan = !old && item.has("orphan");
                if (orphan) keys.insert("orphan");
                fields(item, path, keys);
                const auto& key = item[orphan ? "orphan" : "target"].text();
                auto dot = key.find('.');
                check(utf16Length(key) <= 2 * TZDM_ID + 1 && dot != string::npos &&
                      key.find('.', dot + 1) == string::npos, "BINDING", path);
                Target target;
                if (orphan) {
                    auto id = key.substr(0, dot);
                    identifier(id, path + "/orphan");
                    bool known = false;
                    for (auto& t : schema()["registry"].list())
                        if (t["model"]["params"].has(key.substr(dot + 1))) known = true;
                    check(item["target"].is<std::nullptr_t>() && !ids.count(id) && known, "BINDING", path);
                    target.state = Target::orphan;
                } else {
                    check(controls.count(key), "BINDING", path + "/target");
                    target = controls.at(key);
                }
                check(targets.insert(key).second, "BINDING", path);
                if (macro) {
                    int slot = int(range(item["slot"], path + "/slot", 1, macroCount, true));
                    check(doc.macros[slot - 1].state == Target::unassigned, "BINDING", path + "/slot");
                    doc.macros[slot - 1] = target;
                } else {
                    const auto& id = identifier(item["id"], path + "/id");
                    auto kind = item["kind"].text();
                    check(opaque.insert(id).second && (kind == "device" || kind == "macro"), "BINDING", path);
                }
            }
        }
    }

    void inspect(Value& root, bool old) {
        const bool v1 = root["version"] == Value(1);
        if (old) fields(root, "", {"format", "version", "sound"}, {"view", "bindings"});
        else fields(root, "", {"format", "version", "sound", "layout", "bindings"});
        fields(root["sound"], "/sound", {"modules", "cables", "monitor"});
        modules(root["sound"]["modules"], v1);
        const bool branched = wiring(root.object().at("sound"), old, v1);
        if (old) {
            const auto& view = root["view"];
            if (root.has("view")) {
                fields(view, "", {"panX", "panY", "zoom", "positions"});
                camera(view, "");
                positions(view["positions"], nodes, "", true);
            }
            Value b = Object{{"legacy", root.has("bindings") ? root["bindings"] : Value(List{})}, {"macros", List{}}};
            bindings(b, true);
            if (branched) return;
            root.object()["layout"] = migrateLayout(root["sound"], view, nodes);
            root.object().erase("view");
            root.object()["bindings"] = std::move(b);
            root.object()["version"] = 3;
        } else {
            layout(root["layout"], nodes);
            bindings(root["bindings"], false);
        }
        doc.canonical = canonical(root);
        check(doc.canonical.size() <= 128 * 1024, "SIZE");
    }
};

} // namespace

Document decode(std::string_view bytes, uint32_t generation) {
    check(generation != 0, "RANGE");
    auto root = parse(bytes);
    const bool rack = root["format"].text() == "tzdm.rack";
    const bool isStudy = root["format"].text() == "tzdm.patch" && root["version"] == Value(1);
    const bool old = isStudy || (rack && (root["version"] == Value(1) || root["version"] == Value(2)));
    check(old || (rack && root["version"] == Value(3)), "VERSION");
    check(!old || bytes.size() <= 32 * 1024, "SIZE");
    Builder b;
    b.doc.plan.generation = generation;
    try {
        if (isStudy) root = study(root);
        b.inspect(root, old);
    } catch (const Error&) {
        if (old) throw Error{"LEGACY", {}};
        throw;
    }
    b.doc.original = bytes;
    return std::move(b.doc);
}

std::string snapshot(const Document& doc, const Values& applied) {
    if (doc.legacy()) return doc.original;
    auto root = parse(doc.canonical);
    auto& modules = root.object().at("sound").object().at("modules").list();
    for (unsigned i = 0; i < macroCount; ++i) {
        auto& t = doc.macros[i];
        if (t.state != Target::mapped) continue;
        auto& m = modules.at(t.node);
        const auto& key = tuple(m, "")["slots"]["params"].list().at(t.parameter).text();
        auto path = "/sound/modules/" + to_string(t.node) + "/params/" + key;
        m.object().at("params").object().at(key) = range(applied[i], path, t.min, t.max);
    }
    return canonical(root);
}
} // namespace tzdm::native
