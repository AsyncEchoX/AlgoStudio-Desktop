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
        vector<bool> used(n); // @19
        for (int i=0;i<n;i++) { // @20
            if (!used[i]) { // @21
                vector<string> row; // @22
                for (int j=i;j<n;j++) { // @23
                    if (!used[j] && texts[i]==texts[j]) { // @24
                        used[j]=true; // @25
                        row.push_back(names[j]); // @26
                    }
                }
                if (row.size()>1) { // @29
                    out.push_back(row); // @30
                }
            }
        }
        return out; // @34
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
