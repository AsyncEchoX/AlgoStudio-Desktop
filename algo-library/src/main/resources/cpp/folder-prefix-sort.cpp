class Solution {
public:
    vector<string> removeSubfolders(vector<string>& folder) { // @5
        vector<string> ordered = folder; // @6
        sort(ordered.begin(), ordered.end()); // @7
        unordered_set<string> keep = unordered_set<string>(); // @8
        string parent = ""s; // @9
        for (const auto& path : ordered) { // @10
            if (parent == ""s || !path.starts_with(parent + "/"s)) { // @11
                keep.insert(path); // @12
                parent = path; // @13
            }
        }
        vector<string> result = vector<string>(); // @16
        for (const auto& path : folder) { // @17
            if (keep.contains(path)) { // @18
                result.push_back(path); // @19
            }
        }
        return result; // @22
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
