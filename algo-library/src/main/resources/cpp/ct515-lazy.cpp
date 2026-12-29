class Solution {
public:
    struct Item { optional<int> value; vector<Item> children; }; // 整数项由可选值表示，列表项保存自己的子项。
    vector<string> iterate(const vector<Item>& nested, const vector<string>& ops) { // @5
        vector<string> result; // @6
        vector<const Item*> pending; // @7
        for (int i = int(nested.size()) - 1; i >= 0; i--) { // @8
            pending.push_back(&nested[i]); // @9
        }
        for (const string& cmd : ops) { // @11
            while (!pending.empty() && !pending.back()->value) { // @12
                const auto& children = pending.back()->children; // @13
                pending.pop_back(); // 移除列表指针，输入中的原列表仍然有效。
                for (int i = int(children.size()) - 1; i >= 0; i--) { // @14
                    pending.push_back(&children[i]); // @15
                }
            }
            if (cmd == "hasNext") { // @18
                result.push_back(pending.empty() ? "false" : "true"); // @19
            } else { // @20
                result.push_back(to_string(*pending.back()->value)); // @21
                pending.pop_back(); // 消费刚刚返回的整数。
            }
        }
        return result; // @24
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
