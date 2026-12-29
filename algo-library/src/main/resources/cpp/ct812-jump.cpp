class Solution {
public:
    string decodeAtIndex(const string& s, int k) { // @5
        long long pos = k - 1; // @6
        int n = int(s.size()); // @7
        vector<long long> lens(n + 1); // @8
        int end = 0; // @9
        while (lens[end] <= pos) { // @10
            char ch = s[end]; // @11
            if (ch >= 'a') { // @12
                lens[end + 1] = lens[end] + 1; // @13
            } else { // @14
                lens[end + 1] = lens[end] * (ch - '0'); // @15
            }
            ++end; // @17
        }
        while (end > 0) { // @19
            int lo = 1; // @20
            int hi = end; // @21
            while (lo < hi) { // @22
                int mid = (lo + hi) / 2; // @23
                if (lens[mid] > pos) { // @24
                    hi = mid; // @25
                } else { // @26
                    lo = mid + 1; // @27
                }
            }
            int i = lo - 1; // @30
            if (s[i] >= 'a') { // @31
                return s.substr(i, 1); // @32
            }
            pos %= lens[i]; // @34
            end = i; // @35
        }
        return ""; // @37
    }
};
%%
auto a=in.line(); in.range(int(a.size()),2,100);
for(char ch:a) in.check(string("abcdefghijklmnopqrstuvwxyz23456789").find(ch)!=string::npos,"请检查字符串字符。");
int b=in.range(in.num(),1,1000000000);
long long len=0; for(char ch:a) { in.check(ch>='a' || len>0,"首位应为字母。"); if(len<b) len=ch>='a'?len+1:len*(ch-'0'); } in.check(b<=len,"位置超出解码长度。");
return s.decodeAtIndex(a, b);
