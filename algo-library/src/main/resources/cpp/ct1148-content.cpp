class Solution {
public:
    vector<vector<string>> findDuplicate(const vector<string>& paths) { // @5
        vector<vector<string>> out; // @6
        vector<string> names; // @7
        vector<string> texts; // @8
        for (const auto& line:paths) { // @9
            vector<string> cols; // @10
            istringstream input(line); // 只读取内存中的描述文本。
            for (string x;input>>x;) cols.push_back(x); // 按单个空格分词。
            for (int i=1;i<int(cols.size());i++) { // @11
                const string& token=cols[i]; // @12
                int cut=token.find('('); // @13
                names.push_back(cols[0]+"/"+token.substr(0,cut)); // @14
                texts.push_back(token.substr(cut+1,token.size()-cut-2)); // @15
            }
        }
        int n=names.size(); // @18
        unordered_map<string,int> index; // @19
        vector<vector<string>> groups; // @20
        for (int i=0;i<n;i++) { // @21
            const string& text=texts[i]; // @22
            if (!index.count(text)) { // @23
                index[text]=groups.size(); // @24
                groups.emplace_back(); // @25
            }
            int k=index.at(text); // @27
            groups[k].push_back(names[i]); // @28
        }
        for (const auto& group:groups) { // @30
            if (group.size()>1) { // @31
                out.push_back(group); // @32
            }
        }
        return out; // @35
    }
};
%%
auto raw=in.line();
vector<string> paths;
size_t k=0;
for(size_t j=0;j<=raw.size();j++) if(j==raw.size() || raw[j]==';'){paths.push_back(raw.substr(k,j-k)); k=j+1;}
in.check(raw.size()<=500 && paths.size()<=16,"输入至多五百字符和十六个目录描述。");
set<string> seen;
regex linePattern("[A-Za-z0-9]+(/[A-Za-z0-9]+)*( [A-Za-z0-9]+[.][A-Za-z0-9]+[(][A-Za-z0-9]+[)])+");
for(const auto& line:paths){
    in.check(regex_match(line,linePattern),"请检查文件描述。");
    istringstream input(line);
    string folder,v;
    input>>folder;
    while(input>>v) in.check(seen.insert(folder+"/"+v.substr(0,v.find('('))).second && seen.size()<=32,"至多三十二个文件，完整路径不能重复。");
}
return s.findDuplicate(paths);
