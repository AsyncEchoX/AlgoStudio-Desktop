class Solution {
public:
    struct Item { optional<int> value; vector<Item> children; }; // 整数项由可选值表示，列表项保存自己的子项。
    vector<string> iterate(const vector<Item>& nested, const vector<string>& ops) { // @5
        vector<string> result; // @6
        vector<const vector<Item>*> levels; // @7
        levels.push_back(&nested); // @8
        vector<int> index; // @9
        index.push_back(0); // @10
        vector<int> flat; // @11
        while (!levels.empty()) { // @12
            const auto& current = *levels.back(); // @13
            int i = index.back(); // @14
            if (i == int(current.size())) { // @15
                levels.pop_back(); // @16
                index.pop_back(); // @17
                continue; // @18
            }
            index.back() = i + 1; // @20
            if (current[i].value) { // @21
                flat.push_back(*current[i].value); // @22
            } else { // @23
                levels.push_back(&current[i].children); // @24
                index.push_back(0); // @25
            }
        }
        int pos = 0; // @28
        for (const string& cmd : ops) { // @29
            if (cmd == "hasNext") { // @30
                result.push_back(pos < int(flat.size()) ? "true" : "false"); // @31
            } else { // @32
                result.push_back(to_string(flat[pos])); // @33
                pos++; // @34
            }
        }
        return result; // @37
    }
};
%%
string line = in.line(), spaced;
in.check(line.size() <= 120, "输入限 120 个字符。");
for (char c : line) {
    if (c == '[' || c == ']') spaced += string(" ") + c + " ";
    else spaced += c;
}
Solution::Item root;
vector<Solution::Item*> path{&root};
int count = 0;
istringstream input(spaced);
for (string token; input >> token;) {
    if (token == "[") {
        path.back()->children.emplace_back();
        path.push_back(&path.back()->children.back());
    } else if (token == "]") {
        in.check(path.size() > 1, "缺左括号。");
        path.pop_back();
    } else {
        int first = token[0] == '-' ? 1 : 0;
        in.check(int(token.size()) > first && int(token.size()) <= first+3 && token.find_first_not_of("0123456789", first)==string::npos, "请输入整数或方括号。");
        path.back()->children.push_back({in.integer(token), {}});
        count++;
    }
}
in.check(path.size()==1 && root.children.size()==1 && !root.children.front().value, "请输入一份完整的嵌套列表。");
auto ops = in.words();
in.check(ops.size() <= 60, "操作最多 60 条。");
for (const auto& cmd : ops) {
    if (cmd == "next") in.check(--count >= 0, "没有可取的整数。");
    else in.check(cmd == "hasNext", "只支持 next 和 hasNext。");
}
return s.iterate(root.children.front().children, ops);
