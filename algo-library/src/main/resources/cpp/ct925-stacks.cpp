class Solution {
public:
    vector<string> browserHistory(string home, vector<string>& ops, vector<string>& args) { // @5
        int n = int(ops.size()); // @6
        vector<string> out; // @7
        vector<string> past; // @8
        vector<string> future; // @9
        string current = home; // @10
        for (int i = 0; i < n; ++i) { // @11
            if (ops[i] == "visit") { // @12
                past.push_back(current); // @13
                future.clear(); // @14
                current = args[i]; // @15
            }
            else { // @17
                int steps = stoi(args[i]); // @18
                if (ops[i] == "back") { // @19
                    while (steps > 0 && !past.empty()) { // @20
                        future.push_back(current); // @21
                        current = past.back(); past.pop_back(); // @22
                        steps -= 1; // @23
                    }
                }
                else { // @26
                    while (steps > 0 && !future.empty()) { // @27
                        past.push_back(current); // @28
                        current = future.back(); future.pop_back(); // @29
                        steps -= 1; // @30
                    }
                }
                out.push_back(current); // @33
            }
        }
        return out; // @36
    }
};
%%
auto h=in.line();auto op=in.words(),args=in.words();
in.check(int(op.size()) == int(args.size()) && int(op.size()) <= 28,"操作数量或参数数量无效。");
in.check(regex_match(h,regex("[a-zA-Z0-9./-]{1,32}")),"首页名无效。");
for(int i=0;i<int(op.size());i++){if(op[i]=="visit")in.check(regex_match(args[i],regex("[a-zA-Z0-9./-]{1,32}")),"页面名无效。");else in.check((op[i]=="back"||op[i]=="forward") && regex_match(args[i],regex("[1-9][0-9]{0,5}|1000000")),"操作或步数无效。");}

return s.browserHistory(h,op,args);
