class Solution {
public:
    vector<bool> runCommands(vector<string>& commands) { // @5
        unordered_set<string> words = unordered_set<string>(); // @6
        unordered_set<string> prefixes = unordered_set<string>(); // @7
        vector<bool> ans = vector<bool>(); // @8
        for (const auto& cmd : commands) { // @9
            string word = cmd.substr(1, (int(cmd.size())) - 1); // @10
            if (cmd[0] == '+') { // @11
                words.insert(word); // @12
                for (int i = 1; i < int(word.size()) + 1; ++i) { // @13
                    prefixes.insert(word.substr(0, i - 0)); // @14
                }
            } else { // @16
                bool ok = cmd[0] == '?' ? words.contains(word) : prefixes.contains(word); // @17
                ans.push_back(ok); // @18
            }
        }
        return ans; // @21
    }
};
%%
auto commands = in.words();
int total = 0;
for (const auto& op : commands) {
    in.check((2 <= int(op.size()) && int(op.size()) <= 13) && "+?^"s.find(op[0]) != string::npos, "用 +、?、^ 加上单词。"s);
    total += int(op.size()) - 1;
    for (int i = 1; i < int(op.size()); ++i) {
        in.check('a' <= op[i] && op[i] <= 'z', "只接受小写英文字母。"s);
    }
}
in.check(total <= 60, "单词字母总数至多 60。"s);
return s.runCommands(commands);
