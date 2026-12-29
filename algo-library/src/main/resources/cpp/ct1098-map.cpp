class Solution {
public:
    vector<int> simulate(const vector<string>& ops) { // @5
        FileSystem fs; // @6
        vector<int> out; // @7
        for (const auto& op:ops) { // @8
            int eq=op.find('=')==string::npos?-1:int(op.find('=')); // @9
            if (eq<0) { // @10
                out.push_back(fs.get(op)); // @11
            } else { // @12
                string path=op.substr(0,eq); // @13
                int value=stoi(op.substr(eq+1)); // @14
                out.push_back(fs.createPath(path,value)?1:0); // @15
            }
        }
        return out; // @18
    }
    struct FileSystem { // @20
        unordered_map<string,int> values; // @21
        bool createPath(const string& path,int value) { // @22
            int cut=path.rfind('/'); // @23
            string parent=path.substr(0,cut); // @24
            if (values.count(path) || (cut>0 && !values.count(parent))) { // @25
                return false; // @26
            }
            values[path]=value; // @28
            return true; // @29
        }
        int get(const string& path) { // @31
            return values.count(path)?values.at(path):-1; // @32
        }
    };
};
%%
auto ops=in.words();
in.check(ops.size()<=24,"至多 24 项操作。");
regex form("(/[a-z]+)+(=[1-9][0-9]{0,7})?");
for(auto& op:ops) in.check(op.size()<=60 && regex_match(op,form),"请使用小写路径和正整数。");
return s.simulate(ops);
