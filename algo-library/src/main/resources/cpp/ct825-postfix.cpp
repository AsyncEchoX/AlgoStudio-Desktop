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
        vector<string> post; // @33
        vector<string> ops; // @34
        for (const auto& token : tokens) { // @35
            char ch = token[0]; // @36
            if (ch >= '0') { // @37
                post.push_back(token); // @38
            } else { // @39
                if (ch == '(') { // @40
                    ops.push_back(token); // @41
                } else { // @42
                    while (!ops.empty()) { // @43
                        char top = ops.back()[0]; // @44
                        if (top == '(' || (ch == '*' && top != '*')) { // @45
                            break; // @46
                        }
                        post.push_back(ops.back()); ops.pop_back(); // @48
                    }
                    if (ch == ')') { // @50
                        ops.pop_back(); // @51
                    } else { // @52
                        ops.push_back(token); // @53
                    }
                }
            }
        }
        while (!ops.empty()) { // @58
            post.push_back(ops.back()); ops.pop_back(); // @59
        }
        vector<map<string, long long>> stack; // @61
        for (const auto& token : post) { // @62
            char ch = token[0]; // @63
            map<string, long long> poly; // @64
            if (ch >= '0') { // @65
                string key = ""; // @66
                long long coefficient = 1; // @67
                if (ch >= 'a') { // @68
                    if (assigned.count(token)) { // @69
                        coefficient = assigned.at(token); // @70
                    } else { // @71
                        key = "*" + token; // @72
                    }
                } else { // @74
                    coefficient = stoll(token); // @75
                }
                poly[key] = coefficient; // @77
            } else { // @78
                auto b = move(stack.back()); stack.pop_back(); // @79
                auto a = move(stack.back()); stack.pop_back(); // @80
                if (ch == '*') { // @81
                    for (const auto& [x, vx] : a) { // @82
                        for (const auto& [y, vy] : b) { // @83
                            string raw = x + y; // @84
                            vector<string> factors; // @85
                            int pos = 0; // @86
                            while (pos < int(raw.size())) { // @87
                                ++pos; // @88
                                int begin = pos; // @89
                                while (pos < int(raw.size()) && raw[pos] != '*') { // @90
                                    ++pos; // @91
                                }
                                factors.push_back(raw.substr(begin, pos - begin)); // @93
                            }
                            sort(factors.begin(), factors.end()); // @95
                            string canonical = ""; // @96
                            for (const auto& name : factors) { // @97
                                canonical += "*" + name; // @98
                            }
                            long long delta = a.at(x) * b.at(y); // @100
                            poly[canonical] += delta; // @101
                        }
                    }
                } else { // @104
                    poly = a; // @105
                    for (const auto& [key, value] : b) { // @106
                        long long delta = ch == '+' ? b.at(key) : -b.at(key); // @107
                        poly[key] += delta; // @108
                    }
                }
            }
            stack.push_back(poly); // @112
        }
        const auto& result = stack.back(); // @114
        vector<string> answer; // @115
        int maxDegree = 0; // @116
        map<string, int> degrees; // @117
        for (const auto& [key, value] : result) { // @118
            int d = 0; // @119
            for (int j = 0; j < int(key.size()); ++j) { // @120
                if (key[j] == '*') { // @121
                    ++d; // @122
                }
            }
            degrees[key] = d; // @125
            maxDegree = max(maxDegree, d); // @126
        }
        for (int d = maxDegree; d >= 0; --d) { // @128
            for (const auto& [key, value] : result) { // @129
                long long coefficient = result.at(key); // @130
                if (degrees.at(key) == d && coefficient != 0) { // @131
                    answer.push_back(to_string(coefficient) + key); // @132
                }
            }
        }
        return answer; // @136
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
