class Solution {
public:
    vector<int> simulate(const vector<string>& ops) { // @5
        MapSum table; // @6
        vector<int> out; // @7
        for (const auto& op:ops) { // @8
            int eq=op.find('=')==string::npos ? -1 : int(op.find('=')); // @9
            if (eq<0) { // @10
                int value=table.sum(op); // @11
                out.push_back(value); // @12
            } else { // @13
                string key=op.substr(0,eq); // @14
                int value=stoi(op.substr(eq+1)); // @15
                table.insert(key,value); // @16
            }
        }
        return out; // @19
    }
    struct MapSum { // @21
        unordered_map<string,int> values; // @22
        unordered_map<string,int> totals; // @23
        void insert(const string& key,int value) { // @24
            int delta=value-values[key]; // @25
            values[key]=value; // @26
            for (int i=1;i<=int(key.size());i++) { // @27
                string prefix=key.substr(0,i); // @28
                totals[prefix]+=delta; // @29
            }
        }
        int sum(const string& prefix) { // @32
            return totals.count(prefix)?totals.at(prefix):0; // @33
        }
    };
};
%%
auto ops=in.words();
in.check(ops.size()<=32,"至多 32 次操作。");
regex form("[a-z]{1,20}(=[0-9]{1,4})?");
for(const auto& op:ops){
    in.check(regex_match(op,form),"输入小写前缀或键=正整数。");
    auto eq=op.find('=');
    if(eq!=string::npos) in.range(stoi(op.substr(eq+1)),1,1000);
}
return s.simulate(ops);
