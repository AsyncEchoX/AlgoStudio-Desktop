class Solution {
public:
    vector<int> splitIntoFibonacci(const string& num) { // @5
        int n = int(num.size()); // @6
        vector<int> path(n); // @7
        for (int i = 1; i <= min(10, n - 2); ++i) { // @8
            if (i > 1 && num[0] == '0') { // @9
                break; // @10
            }
            long long a = stoll(num.substr(0, i)); // @12
            if (a > 2147483647) { // @13
                break; // @14
            }
            for (int j = i + 1; j <= min(i + 10, n - 1); ++j) { // @16
                if (j > i + 1 && num[i] == '0') { // @17
                    break; // @18
                }
                long long b = stoll(num.substr(i, j - i)); // @20
                if (b > 2147483647) { // @21
                    break; // @22
                }
                path[0] = int(a); // @24
                path[1] = int(b); // @25
                int size = 2; // @26
                int pos = j; // @27
                while (pos < n) { // @28
                    long long sum = static_cast<long long>(path[size - 2]) + path[size - 1]; // @29
                    string part = to_string(sum); // @30
                    bool valid = sum <= 2147483647 && num.compare(pos, part.size(), part) == 0; // @31
                    if (!valid) { // @32
                        break; // @33
                    }
                    path[size] = int(sum); // @35
                    ++size; // @36
                    pos += int(part.size()); // @37
                }
                if (pos == n) { // @39
                    return vector<int>(path.begin(), path.begin() + size); // @40
                }
            }
        }
        return {}; // @44
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,36);
for(char ch:a) in.check(string("0123456789").find(ch)!=string::npos,"请检查字符串字符。");
return s.splitIntoFibonacci(a);
