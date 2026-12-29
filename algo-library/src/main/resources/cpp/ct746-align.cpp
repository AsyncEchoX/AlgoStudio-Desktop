class Solution {
public:
    vector<string> ipToCIDR(long long start, int n) { // @5
        vector<string> out; // @6
        while (n > 0) { // @7
            int size = 1; // @8
            int prefix = 32; // @9
            while (size * 2 <= n && start % (size * 2) == 0) { // @10
                size *= 2; // @11
                prefix -= 1; // @12
            }
            long long base = start; // @14
            string text; // @15
            for (int shift = 24; shift >= 0; shift -= 8) { // @16
                if (shift < 24) { // @17
                    text += "."; // @18
                }
                text += to_string((base >> shift) & 255); // @20
            }
            out.push_back(text + "/" + to_string(prefix)); // @22
            start += size; // @23
            n -= size; // @24
        }
        return out; // @26
    }
};
%%
auto ip=in.line(); int n=in.range(in.num(),1,1000);
in.check(regex_match(ip,regex("(0|[1-9][0-9]{0,2})([.](0|[1-9][0-9]{0,2})){3}")),"地址格式无效。");
long long a=0; istringstream src(ip); string t; while(getline(src,t,'.')) a=a*256+in.range(stoi(t),0,255);
in.check(a+n<=4294967296LL,"地址越界。");
return s.ipToCIDR(a,n);
