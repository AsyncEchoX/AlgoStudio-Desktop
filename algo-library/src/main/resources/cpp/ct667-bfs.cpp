class Solution {
public:
    vector<int> shortestToChar(const string& s, const string& c) { // @5
        int n = int(s.size()); // @6
        vector<int> dist(n); // @7
        vector<int> queue(n); // @8
        int head = 0; // @9
        int tail = 0; // @10
        for (int i = 0; i < n; ++i) { // @11
            if (s[i] == c[0]) { // @12
                queue[tail] = i; // @13
                ++tail; // @14
            } else { // @15
                dist[i] = -1; // @16
            }
        }
        while (head < tail) { // @19
            int i = queue[head]; // @20
            ++head; // @21
            for (int d = -1; d <= 1; d += 2) { // @22
                int j = i + d; // @23
                if (j >= 0 && j < n && dist[j] < 0) { // @24
                    dist[j] = dist[i] + 1; // @25
                    queue[tail] = j; // @26
                    ++tail; // @27
                }
            }
        }
        return dist; // @31
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,48);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,1);
for(char ch:b) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
in.check(a.find(b)!=string::npos,"目标字符必须已出现。");
return s.shortestToChar(a, b);
