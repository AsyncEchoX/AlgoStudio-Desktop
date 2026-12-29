class Solution {
public:
    vector<vector<string>> simulate(const vector<vector<string>>& cmd) { // @5
        FileSystem fs; // @6
        vector<vector<string>> out; // @7
        for (const auto& row:cmd) { // @8
            const string& op=row[0]; // @9
            const string& path=row[1]; // @10
            if (op=="mkdir") { // @11
                fs.mkdir(path); // @12
            } else if (op=="add") { // @13
                fs.addContentToFile(path,row[2]); // @14
            } else if (op=="ls") { // @15
                out.push_back(fs.ls(path)); // @16
            } else { // @17
                out.push_back({fs.readContentFromFile(path)}); // @18
            }
        }
        return out; // @21
    }
    struct FileSystem { // @23
        unordered_map<string,string> files; // @24
        unordered_map<string,set<string>> children; // @25
        void linkName(const string& path) { // @26
            int cut=path.rfind('/'); // @27
            string parent=cut==0?"/":path.substr(0,cut); // @28
            string name=path.substr(cut+1); // @29
            children[parent].insert(name); // @30
        }
        void mkdir(const string& path) { // @32
            int n=path.size(); // @33
            for (int i=1;i<=n;i++) { // @34
                if (i==n || path[i]=='/') { // @35
                    string dir=path.substr(0,i); // @36
                    linkName(dir); // @37
                }
            }
        }
        void addContentToFile(const string& path,const string& content) { // @41
            linkName(path); // @42
            files[path]+=content; // @43
        }
        string readContentFromFile(const string& path) { // @45
            return files.at(path); // @46
        }
        vector<string> ls(const string& path) { // @48
            if (files.count(path)) { // @49
                return {path.substr(path.rfind('/')+1)}; // @50
            }
            vector<string> names(children[path].begin(),children[path].end()); // @52
            sort(names.begin(),names.end()); // @53
            return names; // @54
        }
    };
};
%%
auto raw=in.words();
in.check(raw.size()<=24,"至多二十四条操作。");
vector<vector<string>> cmd;
set<string> dirs{"/"},files;
for(auto token:raw){
    vector<string> parts;
    size_t start=0;
    for(size_t k=0;k<=token.size();k++) if(k==token.size() || token[k]==':'){parts.push_back(token.substr(start,k-start)); start=k+1;}
    string op=parts[0];
    bool add=op=="add";
    in.check((add || op=="mkdir" || op=="ls" || op=="read") && parts.size()==(add?3:2),"操作格式错误。");
    string path=parts[1];
    in.check(path.size()<=48 && (regex_match(path,regex("(/[a-z]+)+")) || (op=="ls" && path=="/")),"请使用合法的小写绝对路径。");
    string text=add?parts[2]:"";
    if(add) in.check(regex_match(text,regex("[a-z]{1,24}")),"追加内容为 1 至 24 个小写字母。");
    if(op=="mkdir"){
        for(size_t k=1;k<=path.size();k++){
            if(k==path.size() || path[k]=='/'){
                auto d=path.substr(0,k);
                in.check(!files.count(d),"文件不能作为目录。");
                dirs.insert(d);
            }
        }
    } else if(add) {
        auto k=path.rfind('/');
        in.check(dirs.count(k==0?"/":path.substr(0,k)) && !dirs.count(path),"文件父目录必须存在且不能覆盖目录。");
        files.insert(path);
    } else in.check(files.count(path) || (op=="ls" && dirs.count(path)),"找不到相应文件或目录。");
    cmd.push_back({op,path,text});
}
return s.simulate(cmd);
