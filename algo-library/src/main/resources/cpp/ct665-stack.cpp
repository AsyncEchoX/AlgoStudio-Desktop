class Solution {
public:
    vector<int> splitIntoFibonacci(const string& num) { // @5
        int n = int(num.size()); // @6
        vector<int> path(n); // @7
        vector<int> start(n + 1); // @8
        vector<int> end(n + 1); // @9
        end[0] = 1; // @10
        int depth = 0; // @11
        while (depth >= 0) { // @12
            int left = start[depth]; // @13
            int right = end[depth]; // @14
            if (left == n && depth >= 3) { // @15
                return vector<int>(path.begin(), path.begin() + depth); // @16
            }
            bool stop = right > n || right - left > 10; // @18
            if (stop || (right > left + 1 && num[left] == '0')) { // @19
                --depth; // @20
            } else { // @21
                ++end[depth]; // @22
                long long value = stoll(num.substr(left, right - left)); // @23
                long long target = value; // @24
                if (depth >= 2) { // @25
                    target = static_cast<long long>(path[depth - 2]) + path[depth - 1]; // @26
                }
                if (value > target || value > 2147483647) { // @28
                    --depth; // @29
                } else { // @30
                    if (value == target) { // @31
                        path[depth] = int(value); // @32
                        ++depth; // @33
                        start[depth] = right; // @34
                        end[depth] = right + 1; // @35
                    }
                }
            }
        }
        return {}; // @40
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,36);
for(char ch:a) in.check(string("0123456789").find(ch)!=string::npos,"请检查字符串字符。");
return s.splitIntoFibonacci(a);
