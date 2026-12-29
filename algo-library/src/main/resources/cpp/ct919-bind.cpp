class Solution {
public:
    bool patternMatching(const string& pattern, const string& value) { // @5
        int m = int(pattern.size()); // @6
        int n = int(value.size()); // @7
        vector<vector<int>> stack; // @8
        stack.push_back({0, 0, 0, -1, 0, -1}); // @9
        while (!stack.empty()) { // @10
            auto state = stack.back(); stack.pop_back(); // @11
            int i = state[0]; // @12
            int pos = state[1]; // @13
            if (i == m) { // @14
                if (pos == n) { // @15
                    return true; // @16
                }
            } else { // @18
                int slot = pattern[i] == 'a' ? 2 : 4; // @19
                int other = 6 - slot; // @20
                int width = state[slot + 1]; // @21
                if (width < 0) { // @22
                    for (int k = n - pos; k >= 0; --k) { // @23
                        bool equal = state[other + 1] == k && value.compare(pos, k, value, state[other], k) == 0; // @24
                        if (!equal) { // @25
                            auto next = state; // @26
                            next[slot] = pos; // @27
                            next[slot + 1] = k; // @28
                            next[0] = i + 1; // @29
                            next[1] = pos + k; // @30
                            stack.push_back(next); // @31
                        }
                    }
                } else { // @34
                    int start = state[slot]; // @35
                    if (pos + width <= n && value.compare(pos, width, value, start, width) == 0) { // @36
                        state[0] = i + 1; // @37
                        state[1] = pos + width; // @38
                        stack.push_back(state); // @39
                    }
                }
            }
        }
        return false; // @44
    }
};
%%
auto a=in.line(); in.range(int(a.size()),0,16);
for(char ch:a) in.check(string("ab").find(ch)!=string::npos,"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),0,24);
for(char ch:b) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.patternMatching(a, b);
