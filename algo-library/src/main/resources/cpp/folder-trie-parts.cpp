class Solution {
public:
    vector<string> removeSubfolders(vector<string>& folder) { // @5
        vector<unordered_map<string, int>> children = vector<unordered_map<string, int>>(); // @6
        children.push_back(unordered_map<string, int>()); // @7
        unordered_set<int> ends = unordered_set<int>(); // @8
        for (const auto& path : folder) { // @9
            string body = path.substr(1, (int(path.size())) - 1); // @10
            vector<string> parts = [&] { vector<string> parts; size_t start = 0; for (size_t end = 0; end <= body.size(); ++end) if (end == body.size() || body[end] == "/"s[0]) { parts.push_back(body.substr(start, end - start)); start = end + 1; } return parts; }(); // @11
            int node = 0; // @12
            for (const auto& part : parts) { // @13
                if (!children[node].contains(part)) { // @14
                    children[node][part] = int(children.size()); // @15
                    children.push_back(unordered_map<string, int>()); // @16
                }
                node = children[node][part]; // @18
            }
            ends.insert(node); // @20
        }
        vector<string> result = vector<string>(); // @22
        for (const auto& path : folder) { // @23
            string body = path.substr(1, (int(path.size())) - 1); // @24
            vector<string> parts = [&] { vector<string> parts; size_t start = 0; for (size_t end = 0; end <= body.size(); ++end) if (end == body.size() || body[end] == "/"s[0]) { parts.push_back(body.substr(start, end - start)); start = end + 1; } return parts; }(); // @25
            int node = 0; // @26
            bool nested = false; // @27
            for (const auto& part : parts) { // @28
                if (ends.contains(node)) { // @29
                    nested = true; // @30
                    break; // @31
                }
                node = children[node][part]; // @33
            }
            if (!nested) { // @35
                result.push_back(path); // @36
            }
        }
        return result; // @39
    }
};
%%
auto folder = in.words();
in.check(int(folder.size()) <= 20, "至多输入 20 条路径。"s);
unordered_set<string> seenIn = unordered_set<string>();
int totalIn = 0;
for (const auto& pathIn : folder) {
    totalIn += int(pathIn.size());
    in.check(totalIn <= 160 && int(pathIn.size()) >= 2 && pathIn[0] == '/' && pathIn[int(pathIn.size()) - 1] != '/', "路径须以斜杠开头，以目录名结尾，总长至多 160。"s);
    in.check(!seenIn.contains(pathIn), "请勿输入重复路径。"s);
    seenIn.insert(pathIn);
    for (int iIn = 1; iIn < int(pathIn.size()); ++iIn) {
        char chIn = pathIn[iIn];
        in.check('a' <= chIn && chIn <= 'z' || chIn == '/' && pathIn[iIn - 1] != '/', "每级目录须为非空小写字母串。"s);
    }
}
return s.removeSubfolders(folder);
