class Solution {
public:
    vector<string> basicCalculatorIV(const string& expression, const vector<string>& evalvars, const vector<int>& evalints) { // @5
        int n = int(expression.size()); // @6
        map<string, long long> assigned; // @7
        for (int i = 0; i < int(evalvars.size()); ++i) { // @8
            assigned[evalvars[i]] = evalints[i]; // @9
        }
        vector<string> tokens; // @11
        int at = 0; // @12
        while (at < n) { // @13
            int first = at; // @14
            char ch = expression[at]; // @15
            ++at; // @16
            if (ch != ' ') { // @17
                if (ch >= 'a') { // @18
                    while (at < n && expression[at] >= 'a') { // @19
                        ++at; // @20
                    }
                } else { // @22
                    if (ch >= '0' && ch <= '9') { // @23
                        while (at < n && expression[at] >= '0' && expression[at] <= '9') { // @24
                            ++at; // @25
                        }
                    }
                }
                string token = expression.substr(first, at - first); // @29
                tokens.push_back(token); // @30
            }
        }
        int size = int(tokens.size()); // @33
        vector<int> lo(size); // @34
        vector<int> hi(size); // @35
        vector<int> cut(size); // @36
        vector<int> child(size); // @37
        int count = 1; // @38
        hi[0] = size - 1; // @39
        int p = 0; // @40
        while (p < count) { // @41
            int l = lo[p]; // @42
            int r = hi[p]; // @43
            int split = -1; // @44
            int level = 0; // @45
            for (int j = l; j <= r; ++j) { // @46
                char ch = tokens[j][0]; // @47
                if (ch == '(') { // @48
                    ++level; // @49
                }
                if (ch == ')') { // @51
                    --level; // @52
                }
                if (level == 0 && (ch == '+' || ch == '-' || ch == '*')) { // @54
                    if (ch != '*' || split < 0 || tokens[split] == "*") { // @55
                        split = j; // @56
                    }
                }
            }
            if (split >= 0) { // @60
                cut[p] = split; // @61
                child[p] = count; // @62
                lo[count] = l; // @63
                hi[count] = split - 1; // @64
                lo[count + 1] = split + 1; // @65
                hi[count + 1] = r; // @66
                count += 2; // @67
                ++p; // @68
            } else { // @69
                if (l == r) { // @70
                    cut[p] = -1; // @71
                    ++p; // @72
                } else { // @73
                    ++lo[p]; // @74
                    --hi[p]; // @75
                }
            }
        }
        vector<vector<string>> names; // @79
        vector<vector<long long>> coeff; // @80
        for (int i = 0; i < count; ++i) { // @81
            names.emplace_back(); // @82
            coeff.emplace_back(); // @83
        }
        for (int id = count - 1; id >= 0; --id) { // @85
            auto& keys = names[id]; // @86
            auto& vals = coeff[id]; // @87
            if (cut[id] < 0) { // @88
                string token = tokens[lo[id]]; // @89
                char ch = token[0]; // @90
                string key = ""; // @91
                long long coefficient = 1; // @92
                if (ch >= 'a') { // @93
                    if (assigned.count(token)) { // @94
                        coefficient = assigned.at(token); // @95
                    } else { // @96
                        key = "*" + token; // @97
                    }
                } else { // @99
                    coefficient = stoll(token); // @100
                }
                keys.push_back(key); // @102
                vals.push_back(coefficient); // @103
            } else { // @104
                int a = child[id]; // @105
                int b = a + 1; // @106
                char op = tokens[cut[id]][0]; // @107
                if (op == '*') { // @108
                    for (int i = 0; i < int(names[a].size()); ++i) { // @109
                        for (int j = 0; j < int(names[b].size()); ++j) { // @110
                            keys.push_back(names[a][i] + names[b][j]); // @111
                            vals.push_back(coeff[a][i] * coeff[b][j]); // @112
                        }
                    }
                } else { // @115
                    for (int u = a; u <= b; ++u) { // @116
                        int sign = u == b && op == '-' ? -1 : 1; // @117
                        for (int j = 0; j < int(names[u].size()); ++j) { // @118
                            keys.push_back(names[u][j]); // @119
                            vals.push_back(sign * coeff[u][j]); // @120
                        }
                    }
                }
            }
            int terms = int(keys.size()); // @125
        }
        map<string, long long> result; // @127
        for (int i = 0; i < int(names[0].size()); ++i) { // @128
            string raw = names[0][i]; // @129
            vector<string> factors; // @130
            int pos = 0; // @131
            while (pos < int(raw.size())) { // @132
                ++pos; // @133
                int begin = pos; // @134
                while (pos < int(raw.size()) && raw[pos] != '*') { // @135
                    ++pos; // @136
                }
                factors.push_back(raw.substr(begin, pos - begin)); // @138
            }
            sort(factors.begin(), factors.end()); // @140
            string canonical = ""; // @141
            for (const auto& name : factors) { // @142
                canonical += "*" + name; // @143
            }
            long long delta = coeff[0][i]; // @145
            result[canonical] += delta; // @146
        }
        vector<string> answer; // @148
        int maxDegree = 0; // @149
        map<string, int> degrees; // @150
        for (const auto& [key, value] : result) { // @151
            int d = 0; // @152
            for (int j = 0; j < int(key.size()); ++j) { // @153
                if (key[j] == '*') { // @154
                    ++d; // @155
                }
            }
            degrees[key] = d; // @158
            maxDegree = max(maxDegree, d); // @159
        }
        for (int d = maxDegree; d >= 0; --d) { // @161
            for (const auto& [key, value] : result) { // @162
                long long coefficient = result.at(key); // @163
                if (degrees.at(key) == d && coefficient != 0) { // @164
                    answer.push_back(to_string(coefficient) + key); // @165
                }
            }
        }
        return answer; // @169
    }
};
%%
auto expr=in.line();
auto names=in.words();
auto vals=in.ints();
in.range(int(expr.size()),1,128);
in.range(int(names.size()),0,100);
in.check(names.size()==vals.size(),"赋值需要一一对应。");
map<string,int> dict;
for(int i=0;i<int(names.size());++i){
    in.range(int(names[i].size()),1,20);
    in.check(names[i].find_first_not_of("abcdefghijklmnopqrstuvwxyz")==string::npos && !dict.count(names[i]),"请检查变量名及重复赋值。");
    dict[names[i]]=in.range(vals[i],-100,100);
}
bool need=true;
int depth=0,count=0;
long long bound=1;
for(int i=0;i<int(expr.size());){
    char ch=expr[i++];
    if(ch==' ') continue;
    if(ch=='('){in.check(need,"左括号前缺运算符。"); ++depth;}
    else if(ch==')'){in.check(!need && depth>0,"括号不匹配。"); --depth;}
    else if(ch=='+' || ch=='-' || ch=='*'){in.check(!need,"缺少操作数。"); need=true;}
    else {
        bool num=ch>='0' && ch<='9';
        in.check(need && (num || (ch>='a' && ch<='z')),"无效操作数。");
        int first=i-1;
        while(i<int(expr.size()) && (num?(expr[i]>='0' && expr[i]<='9'):(expr[i]>='a' && expr[i]<='z'))) ++i;
        string token=expr.substr(first,i-first);
        in.check(token.size()<=(num?9:20),"操作数过长。");
        int v=num?stoi(token):(dict.count(token)?dict.at(token):1);
        long long scale=max(2,abs(v));
        in.check(++count<=16 && bound<=1000000000000000000LL/scale,"演示规模过大。");
        bound*=scale;
        need=false;
    }
}
in.check(!need && depth==0,"表达式不完整。");
return s.basicCalculatorIV(expr,names,vals);
