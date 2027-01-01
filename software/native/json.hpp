#pragma once

#include "codec.hpp"
#include <variant>
#include <vector>

namespace tzdm::native::wire {

inline void check(bool ok, const char* code, std::string_view path = {}) {
    if (!ok) throw Error{code, std::string(path)};
}

struct Value;
using Object = std::map<std::string, Value>;
using List = std::vector<Value>;
using Data = std::variant<std::nullptr_t, bool, double, std::string, List, Object>;

struct Value : Data {
    Value() : Data(nullptr) {}
    Value(std::nullptr_t) : Data(nullptr) {}
    Value(bool b) : Data(b) {}
    Value(double n) : Data(n) {}
    Value(int n) : Data(double(n)) {}
    Value(const char* s) : Data(std::string(s)) {}
    Value(std::string s) : Data(std::move(s)) {}
    Value(Object o) : Data(std::move(o)) {}
    Value(List l) : Data(std::move(l)) {}

    template<class T> bool is() const { return std::holds_alternative<T>(*this); }
    const std::string& text() const {
        static const std::string empty;
        return is<std::string>() ? std::get<std::string>(*this) : empty;
    }
    bool has(const std::string& key) const { return is<Object>() && std::get<Object>(*this).count(key); }
    const Value& operator[](const std::string& key) const {
        static const Value missing;
        return has(key) ? std::get<Object>(*this).at(key) : missing;
    }
    Object& object() { return std::get<Object>(*this); }
    List& list() { return std::get<List>(*this); }
    const List& list() const { return std::get<List>(*this); }
    double number() const { return std::get<double>(*this); }
};

Value parse(std::string_view raw);
// Only call on validated documents and conflict records. All accepted strings
// are ASCII schema fields, slugs, fixed modes or addresses.
std::string canonical(const Value& value);

} // namespace tzdm::native::wire
