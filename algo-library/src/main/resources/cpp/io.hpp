// @text
u16string toUnits(const string& s) {
    u16string out;
    for (size_t i = 0; i < s.size();) {
        unsigned c = (unsigned char)s[i++];
        int rest = c < 128 ? 0 : c < 224 ? 1 : c < 240 ? 2 : 3;
        unsigned u = c & (rest ? (127 >> (rest+1)) : 127);
        for (int j = 0; j < rest; ++j) {
            if (i == s.size() || (s[i] & 192) != 128) throw invalid_argument("输入需要 UTF-8");
            u = (u << 6) | (s[i++] & 63);
        }
        if (u > 0xffff) {
            u -= 0x10000;
            out += char16_t(0xd800 + (u >> 10));
            u = 0xdc00 + (u & 1023);
        }
        out += char16_t(u);
    }
    return out;
}

string asUtf8(const u16string& s) {
    string out;
    for (size_t i = 0; i < s.size(); ++i) {
        unsigned u = s[i];
        if (u >= 0xd800 && u < 0xdc00 && i+1 < s.size() && (s[i+1] & 0xfc00) == 0xdc00) {
            u = 0x10000 + (u-0xd800)*1024 + (s[++i]-0xdc00);
        } else if (u >= 0xd800 && u <= 0xdfff) u = '?';
        if (u < 128) { out += char(u); continue; }
        int n = u < 2048 ? 1 : u < 65536 ? 2 : 3;
        out += char((n == 1 ? 192 : n == 2 ? 224 : 240) | (u >> (6*n)));
        while (n--) out += char(128 | ((u >> (6*n)) & 63));
    }
    return out;
}
// @all
struct In {
    istream& reader;
    explicit In(istream& source = cin) : reader(source) {}
    void check(bool ok, const string& why) {
        if (!ok) throw invalid_argument(why);
    }
    int range(int x, int lo, int hi) {
        check(x >= lo && x <= hi, "超出允许的数值范围");
        return x;
    }
    string line() {
        string s;
        getline(reader, s);
        if (!s.empty() && s.back() == '\r') s.pop_back();
        return s == "\"\"" ? "" : s;
    }
    int integer(const string& token) {
        istringstream stream(token);
        int x;
        check(bool(stream >> x) && (stream >> ws).eof(), "需要 32 位整数");
        return x;
    }
    int num() { return integer(line()); }
    vector<string> split(string s) {
        for (size_t i = 0; i < s.size(); ++i) {
            if (s[i] == '[' || s[i] == ']' || s[i] == ',') s[i] = ' ';
            if (s.compare(i, 3, "，") == 0) s.replace(i, 3, " ");
        }
        istringstream stream(s);
        vector<string> out;
        for (string word; stream >> word;) out.push_back(word);
        check(out.size() <= 128, "每行至多 128 项");
        return out;
    }
    vector<string> words() { return split(line()); }
    vector<int> numbers(const string& s) {
        vector<int> a;
        for (const auto& token : split(s)) a.push_back(integer(token));
        return a;
    }
    vector<int> ints() { return numbers(line()); }
// @grid
    vector<vector<int>> grid() {
        auto s = line();
        vector<vector<int>> rows;
        for (size_t i = 0; i < s.size(); ++i) {
            if (s.compare(i, 3, "；") == 0) s.replace(i, 3, ";");
            if (s[i] == ']') {
                auto j = s.find_first_not_of(" \t,，", i+1);
                if (j < s.size() && s[j] == '[' && s.substr(i+1,j-i-1).find_first_of(",，") != string::npos)
                    s[i] = ';';
            }
        }
        istringstream stream(s);
        for (string row; getline(stream, row, ';');) {
            auto a = numbers(row);
            if (a.empty() && rows.empty() && stream.eof()) return {};
            check(!a.empty() && (rows.empty() || rows.front().size() == a.size()), "矩阵每行必须等长");
            rows.push_back(move(a));
        }
        check(rows.size() <= 128, "矩阵至多 128 行");
        return rows;
    }
// @chars
    vector<vector<char>> chars() {
        vector<vector<char>> out;
        for (auto& word : words()) {
            check(out.empty() || out.front().size() == word.size(), "字符矩阵每行必须等长");
            out.emplace_back(word.begin(),word.end());
        }
        return out;
    }
// @text
    u16string text() { return toUnits(line()); }
    vector<u16string> texts() {
        vector<u16string> out;
        for (const auto& word : words()) out.push_back(toUnits(word));
        return out;
    }
    vector<vector<char16_t>> textGrid() {
        vector<vector<char16_t>> out;
        for (auto& word : texts()) {
            check(out.empty() || out.front().size() == word.size(), "字符矩阵每行必须等长");
            out.emplace_back(word.begin(),word.end());
        }
        return out;
    }
// @commands
    vector<int> initial() {
        auto first = line();
        auto a = first.find_first_not_of(" \t") == first.find('-') && first.find_last_not_of(" \t") == first.find('-')
                 ? vector<int>{} : numbers(first);
        check(a.size() <= 64, "初始序列最多 64 项");
        return a;
    }
    vector<vector<string>> operations() {
        vector<vector<string>> cmds;
        for (string row; getline(reader, row);) {
            if (row.find_first_not_of(" \t\r") == string::npos) continue;
            auto cmd = split(row);
            check(!cmd.empty() && cmds.size() < 60, "操作格式错误或条数过多");
            cmds.push_back(move(cmd));
        }
        return cmds;
    }
// @all
};

template<class T> string render(const T& value) {
    if constexpr (is_same_v<T, bool>) return value ? "true" : "false";
    else if constexpr (is_same_v<T, char>) return string(1, value);
// @text
    else if constexpr (is_same_v<T, u16string>) return asUtf8(value);
    else if constexpr (is_same_v<T, char16_t>) return asUtf8(u16string(1, value));
// @all
    else if constexpr (is_convertible_v<T, string>) return string(value);
    else if constexpr (is_integral_v<T>) return to_string(value);
    else if constexpr (is_floating_point_v<T>) {
        char body[64];
        auto format = (abs(value) >= 1e7 || (value != 0 && abs(value) < 0.001))
            ? chars_format::scientific : chars_format::fixed;
        auto ptr = to_chars(body, body+64, value, format).ptr;
        string number(body, ptr);
        size_t e = number.find('e');
        string digits = number.substr(0, e);
        if (digits.find('.') == string::npos) digits += ".0";
        return digits + (e == string::npos ? "" : "E" + to_string(stoi(number.substr(e+1))));
    } else {
        string out = "[";
        bool first = true;
        auto add = [&](const auto& item) {
            if (!first) out += ", ";
            first = false;
            out += render(item);
        };
        if constexpr (requires { begin(value); end(value); }) {
            for (const auto& item : value) add(item);
        } else {
            apply([&](const auto&... items) { (add(items), ...); }, value);
        }
        return out + "]";
    }
}
