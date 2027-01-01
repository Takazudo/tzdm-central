#include "json.hpp"
#include <charconv>
#include <cmath>
#include <limits>
#include <set>

namespace tzdm::native::wire {
namespace {

// Check the entire byte stream before interpreting JSON, even after a bad token.
void utf8(std::string_view s) {
    size_t i = 0;
    while (i < s.size()) {
        unsigned char first = s[i++];
        if (first < 128) continue;
        check(first >= 0xc2 && first <= 0xf4, "UTF8");
        int count = first < 0xe0 ? 1 : first < 0xf0 ? 2 : 3;
        check(i + count <= s.size(), "UTF8");
        const unsigned char second = s[i];
        check(!(first == 0xe0 && second < 0xa0) && !(first == 0xed && second >= 0xa0) &&
              !(first == 0xf0 && second < 0x90) && !(first == 0xf4 && second >= 0x90), "UTF8");
        while (count--) check((s[i++] & 0xc0) == 0x80, "UTF8");
    }
}

class Parser {
    std::string_view s;
    size_t pos = 0;

    char peek() const { return pos < s.size() ? s[pos] : 0; }
    bool take(char c) {
        if (peek() != c) return false;
        ++pos;
        return true;
    }
    void space() {
        while (take(' ') || take('\n') || take('\r') || take('\t')) {}
    }
    unsigned hex4() {
        unsigned n = 0;
        for (int i = 0; i < 4; ++i) {
            const char c = peek();
            n *= 16;
            if (c >= '0' && c <= '9') n += c - '0';
            else if (c >= 'a' && c <= 'f') n += c - 'a' + 10;
            else if (c >= 'A' && c <= 'F') n += c - 'A' + 10;
            else throw Error{"JSON", {}};
            ++pos;
        }
        return n;
    }
    void unicode(std::string& out) {
        unsigned u = hex4();
        if (u >= 0xd800 && u <= 0xdbff && s.substr(pos, 2) == "\\u") {
            const auto start = pos;
            pos += 2;
            unsigned low = hex4();
            if (low >= 0xdc00 && low <= 0xdfff)
                u = 0x10000 + (u - 0xd800) * 1024 + low - 0xdc00;
            else pos = start;
        }
        // Unpaired escaped surrogates stay distinct for duplicate detection.
        // They cannot occur in any accepted field.
        if (u < 128) out += char(u);
        else {
            if (u < 2048) out += char(0xc0 | (u >> 6));
            else {
                if (u < 65536) out += char(0xe0 | (u >> 12));
                else {
                    out += char(0xf0 | (u >> 18));
                    out += char(0x80 | ((u >> 12) & 63));
                }
                out += char(0x80 | ((u >> 6) & 63));
            }
            out += char(0x80 | (u & 63));
        }
    }
    std::string string() {
        check(take('"'), "JSON");
        std::string out;
        while (!take('"')) {
            check(static_cast<unsigned char>(peek()) >= 32, "JSON");
            if (!take('\\')) out += s[pos++];
            else if (take('u')) unicode(out);
            else {
                constexpr std::string_view escapes = "\"\\/bfnrt";
                auto i = escapes.find(peek());
                check(i != escapes.npos, "JSON");
                out += "\"\\/\b\f\n\r\t"[i];
                ++pos;
            }
        }
        return out;
    }
    bool digit() const { return peek() >= '0' && peek() <= '9'; }
    void digits() {
        check(digit(), "JSON");
        while (digit()) ++pos;
    }
    double number() {
        const auto start = pos;
        const bool negative = take('-');
        const auto first = pos;
        if (!take('0')) digits();
        const auto point = pos;
        if (take('.')) digits();
        const auto end = pos;
        int exponent = 0;
        if (take('e') || take('E')) {
            bool minus = take('-');
            if (!minus) take('+');
            check(digit(), "JSON");
            while (digit()) {
                if (exponent < 1000000) exponent = exponent * 10 + peek() - '0';
                ++pos;
            }
            if (minus) exponent = -exponent;
        }
        double result;
        const auto parsed = std::from_chars(s.data() + start, s.data() + pos, result);
        if (parsed.ec == std::errc::result_out_of_range) {
            // JSON.parse rounds underflow to zero. Overflow is a semantic
            // range error, so preserve it until the field has a path.
            size_t k = first;
            while (k < end && (s[k] == '0' || s[k] == '.')) ++k;
            if (k == end || int(point) - int(k) + exponent < 0) return 0;
            return negative ? -INFINITY : INFINITY;
        }
        check(parsed.ec == std::errc{} && parsed.ptr == s.data() + pos, "JSON");
        return result == 0 ? 0 : result;
    }
    Value value(unsigned depth) {
        space();
        if (peek() == '"') return string();
        if (peek() == '[' || peek() == '{') check(depth < 32, "DEPTH");
        if (take('[')) {
            List items;
            space();
            if (!take(']')) {
                do {
                    items.push_back(value(depth + 1));
                    space();
                } while (take(','));
                check(take(']'), "JSON");
            }
            return items;
        }
        if (take('{')) {
            Object obj;
            space();
            if (!take('}')) {
                do {
                    space();
                    auto key = string();
                    space();
                    check(take(':'), "JSON");
                    check(!obj.count(key), "MEMBER");
                    obj.emplace(std::move(key), value(depth + 1));
                    space();
                } while (take(','));
                check(take('}'), "JSON");
            }
            return obj;
        }
        if (s.substr(pos, 4) == "null") { pos += 4; return nullptr; }
        if (s.substr(pos, 4) == "true") { pos += 4; return true; }
        if (s.substr(pos, 5) == "false") { pos += 5; return false; }
        return number();
    }
public:
    explicit Parser(std::string_view raw) : s(raw) {}
    // The contract checks delimiters and decoded member names before
    // JSON grammar. On malformed syntax reproduce that error priority even
    // when a bad token precedes a duplicate key or excessive nesting.
    void diagnose() {
        struct Level { bool object; std::set<std::string> keys; };
        std::vector<Level> stack;
        pos = 0;
        while (pos < s.size()) {
            char c = s[pos++];
            if (c == '{' || c == '[') {
                check(stack.size() < 32, "DEPTH");
                stack.push_back({c == '{', {}});
            } else if (c == '}' || c == ']') {
                if (!stack.empty()) stack.pop_back();
            } else if (c == '"') {
                const auto start = pos - 1;
                while (pos < s.size() && !take('"')) {
                    if (s[pos++] == '\\') ++pos;
                }
                if (stack.empty() || !stack.back().object) continue;
                space();
                if (peek() == ':') {
                    pos = start;
                    check(stack.back().keys.insert(string()).second, "MEMBER");
                }
            }
        }
    }
    Value read() {
        auto root = value(0);
        space();
        check(pos == s.size(), "JSON");
        return root;
    }
};

std::string decimal(double number) {
    static_assert(std::numeric_limits<double>::is_iec559 && sizeof(double) == 8);
    check(std::isfinite(number), "RANGE");
    if (number == 0) return "0";
    if (number < 0) return "-" + decimal(-number);

    // Start from shortest round-trippable digits, then apply ECMAScript's
    // decimal/exponent cutovers, plus sign and unpadded exponent.
    char buf[32];
    auto written = std::to_chars(buf, buf + sizeof buf, number, std::chars_format::scientific);
    check(written.ec == std::errc{}, "RANGE");
    std::string s(buf, written.ptr);
    const auto e = s.find('e');
    int exponent = std::stoi(s.substr(e + 1));
    s.resize(e);
    if (exponent < -6 || exponent >= 21)
        return s + (exponent < 0 ? "e" : "e+") + std::to_string(exponent);
    if (s.size() > 1) s.erase(1, 1);
    int point = exponent + 1;
    if (point <= 0) return "0." + std::string(-point, '0') + s;
    if (point < int(s.size())) s.insert(point, ".");
    else s.resize(point, '0');
    return s;
}

void append(std::string& out, const Value& v) {
    if (v.is<Object>()) {
        out += '{';
        for (const auto& [key, item] : std::get<Object>(v)) {
            if (out.back() != '{') out += ',';
            out += "\"" + key + "\":";
            append(out, item);
        }
        out += '}';
    } else if (v.is<List>()) {
        out += '[';
        for (const auto& item : v.list()) {
            if (out.back() != '[') out += ',';
            append(out, item);
        }
        out += ']';
    } else if (v.is<std::string>()) out += "\"" + v.text() + "\"";
    else if (v.is<double>()) out += decimal(v.number());
    else if (v.is<bool>()) out += std::get<bool>(v) ? "true" : "false";
    else out += "null";
}

} // namespace

Value parse(std::string_view raw) {
    check(raw.size() <= 128 * 1024, "SIZE");
    utf8(raw);
    Parser p(raw);
    try {
        return p.read();
    } catch (const Error& error) {
        if (error.code == "JSON") p.diagnose();
        throw;
    }
}

std::string canonical(const Value& value) {
    std::string out;
    append(out, value);
    return out + '\n';
}
} // namespace tzdm::native::wire
