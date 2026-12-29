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
        vector<string> keys; // @21
        vector<int> vals; // @22
        int lower(const string& path) { // @23
            int lo=0; // @24
            int hi=keys.size(); // @25
            while (lo<hi) { // @26
                int mid=(lo+hi)/2; // @27
                if (keys[mid]<path) { // @28
                    lo=mid+1; // @29
                } else { // @30
                    hi=mid; // @31
                }
            }
            return lo; // @34
        }
        bool createPath(const string& path,int value) { // @36
            string parent=path.substr(0,path.rfind('/')); // @37
            if (!parent.empty() && get(parent)<0) { // @38
                return false; // @39
            }
            int i=lower(path); // @41
            if (i<int(keys.size()) && keys[i]==path) { // @42
                return false; // @43
            }
            keys.insert(keys.begin()+i,path); // @45
            vals.insert(vals.begin()+i,value); // @46
            return true; // @47
        }
        int get(const string& path) { // @49
            int i=lower(path); // @50
            return i<int(keys.size()) && keys[i]==path?vals[i]:-1; // @51
        }
    };
};
%%
auto ops=in.words();
in.check(ops.size()<=24,"至多 24 项操作。");
regex form("(/[a-z]+)+(=[1-9][0-9]{0,7})?");
for(auto& op:ops) in.check(op.size()<=60 && regex_match(op,form),"请使用小写路径和正整数。");
return s.simulate(ops);
